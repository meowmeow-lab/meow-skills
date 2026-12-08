"""Send a bounded task and keep an append-only local receipt."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
import tempfile


TEXT_TASK = "只根据下面任务文本回复。不使用工具，不查看或修改任何文件，不删除或发布任何内容。\n\n"


def save_json(path, report):
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def command_for(args, brief, task_dir):
    if args.runner == "orca":
        if not args.coordinator or not args.coordinator.startswith("orca_session_id:"):
            raise ValueError("Orca requires --coordinator orca_session_id:<id>")
        if args.resume:
            raise ValueError("Orca resumes through its original coordinator or Dispatch")
        return [args.cli or "orca", "agent", "send", args.coordinator, brief, "--environment", "local", "--json"], None
    if not args.cli:
        raise ValueError("Supply the verified --cli executable or WorkBuddy .mjs path")
    binary = Path(args.cli).resolve(strict=True)
    if not binary.is_file():
        raise ValueError("CLI path must point to a file")
    if args.runner == "workbuddy":
        command = ["node", str(binary)] if binary.suffix.lower() == ".mjs" else [str(binary)]
        command.extend(["-p", "--permission-mode", "plan", "--tools", "",
                        "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}', "--output-format", "json"])
        if args.resume:
            command.extend(["--resume", args.resume])
        return command, TEXT_TASK + brief
    command = [str(binary), "-C", str(task_dir), "--permission-mode", "ask_always"]
    if args.resume:
        command.extend(["--resume", args.resume])
    command.extend(["-p", "-", "--json"])
    return command, TEXT_TASK + brief


def summarize(runner, stdout, stderr, exit_code):
    try:
        data = json.loads(stdout)
    except (ValueError, TypeError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    if runner.startswith("orca"):
        result = data.get("result", {})
        receipt = result.get("receipt", {})
        status = result.get("status") or ("failed" if exit_code else "unverified")
        return {"status": status, "request_id": receipt.get("requestId") or result.get("requestId"),
                "outcome": result.get("outcome")}
    combined = (stdout + "\n" + stderr).casefold()
    if any(marker in combined for marker in ("login_required", "authentication required", "当前未登录")):
        return {"status": "login_required"}
    if exit_code or data.get("is_error") or data.get("error"):
        return {"status": "failed"}
    if not data:
        return {"status": "unverified"}
    return {"status": "response_received", "session_id": data.get("session_id") or data.get("sessionId")}


def run(args):
    records = args.records.resolve()
    records.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    location = Path(tempfile.mkdtemp(prefix=f"{stamp}-", dir=records))
    sandbox = location / "task"
    sandbox.mkdir()
    if args.action == "send":
        brief = args.brief.read_text(encoding="utf-8-sig").strip()
        if not brief:
            raise ValueError("Task brief is empty")
        (location / "brief.md").write_text(brief + "\n", encoding="utf-8")
        command, stdin = command_for(args, brief, sandbox)
        name = args.runner
        timeout = args.timeout
    else:
        command = [args.cli or "orca", "agent", "wait", args.request_id,
                   "--environment", "local", "--timeout", str(args.timeout), "--json"]
        stdin = None
        name = "orca-wait"
        timeout = args.timeout + 12
    summary = {"runner": name, "receipt_dir": str(location)}
    if args.dry_run:
        summary.update(status="planned", input="stdin" if stdin is not None else "argument",
                       command=["<brief>" if args.action == "send" and value == brief else value
                                for value in command])
    else:
        try:
            result = subprocess.run(command, input=stdin, capture_output=True, encoding="utf-8",
                                    errors="replace", cwd=sandbox if name in {"workbuddy", "doubao"} else None,
                                    timeout=timeout, check=False)
        except subprocess.TimeoutExpired as error:
            for filename, raw in (("stdout.txt", error.stdout), ("stderr.txt", error.stderr)):
                if raw:
                    (location / filename).write_bytes(raw if isinstance(raw, bytes) else raw.encode("utf-8"))
            summary["status"] = "observation_timeout"
        except OSError as error:
            summary.update(status="launch_failed", detail=str(error))
        else:
            (location / "stdout.txt").write_text(result.stdout, encoding="utf-8")
            (location / "stderr.txt").write_text(result.stderr, encoding="utf-8")
            summary.update(returncode=result.returncode,
                           **summarize(name, result.stdout, result.stderr, result.returncode))
    save_json(location / "receipt.json", summary)
    print(json.dumps(summary, ensure_ascii=False))
    successful = summary["status"] in {"planned", "accepted", "response_received"}
    completed = summary["status"] == "done" and summary.get("outcome") == "success"
    return 0 if successful or completed else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    send = actions.add_parser("send")
    send.add_argument("runner", choices=("orca", "workbuddy", "doubao"))
    send.add_argument("brief", type=Path)
    send.add_argument("--coordinator")
    send.add_argument("--resume")
    wait = actions.add_parser("wait")
    wait.add_argument("request_id")
    for action, timeout in ((send, 180), (wait, 30)):
        action.add_argument("--records", type=Path, required=True)
        action.add_argument("--cli")
        action.add_argument("--dry-run", action="store_true")
        action.add_argument("--timeout", type=int, default=timeout)
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error("--timeout must be positive")
    try:
        return run(args)
    except (ValueError, OSError) as error:
        parser.exit(2, f"meow-delegate: {error}\n")


if __name__ == "__main__":
    sys.exit(main())
