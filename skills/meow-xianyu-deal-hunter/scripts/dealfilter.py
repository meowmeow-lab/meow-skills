#!/usr/bin/env python3
"""Offline scorer for harvested Xianyu listing cards.

No network. No scraping. You hand it the cards you already collected and it
applies the rubric in references/, printing a verdict plus the reason for
every listing.

Usage:
    python3 dealfilter.py listings.json
    python3 dealfilter.py listings.json --category eyeshadow --max-price 450
    python3 dealfilter.py listings.json --json

Input format (array of objects; only title is strictly required):
[
  {"id": "1000000000001", "title": "Chanel 五色眼影 warm 仅试色",
   "price": 420, "region": "上海", "text": "...", "condition": "swatched",
   "evidence": "T3", "seller_type": "personal"}
]
"""

import argparse
import json
import re
import sys

# --- rubric tables (mirror references/pricing.md and screening.md) -----------

NOISE = {
    "rental": ["出租", "租赁", "免押", "押金", "/天", "租期", "日租"],
    "stall": ["现货实拍", "福利品", "独家", "批发", "厂家", "一件代发"],
    "proxy": ["代拍", "代购", "代抢", "改地址"],
    "wanted": ["求购", "收一台", "有偿"],
    "self_declared_fake": ["非正", "不保证正品", "扣盘", "中样", "小样",
                           "高版本", "1:1", "a货", "工厂直发"],
    "service_ad": ["真假鉴定", "鉴定服务"],
    "counterfeit": ["花之晓", "花织晓", "花枝晓"],
}

RED_FLAGS = ["宝妈", "怀孕", "备孕", "前男友", "分手", "老婆不让买", "出国",
             "移民", "年会奖品", "抽奖", "朋友送的", "小票丢了", "急用钱",
             "清仓", "最后一支"]

# category -> (floor, ceiling, retail); None = unknown category
BANDS = {
    "chanel_eyeshadow": (300, 430, 600),
    "chanel_blush_single": (180, 320, 480),
    "chanel_blush_duo": (260, 420, 600),
    "tf_eyeshadow": (300, 450, 750),
    "tf_blush": (250, 400, 600),
    "ud_single": (40, 100, 210),
    "flower_knows_blush": (30, 70, 120),
    "canmake": (15, 45, 70),
    "brush": (36, 280, 400),
    "highlighter": (150, 420, 600),
    "lashes": (15, 80, 90),
    "lipstick": (80, 180, 280),
    "bag_ck": (200, 300, 900),
}

CONDITION_RANK = {
    "sealed": 4, "swatched": 3, "95": 2, "used": 1, "bad": 0,
}

BAD_CONDITION = ["铁皮", "见底", "剩余2/3", "剩余 2/3", "空盘", "磕碰", "掉漆",
                 "摔裂", "碎渣", "用过一半"]

SEALED_HINTS = ["全新未拆", "未拆封", "密封", "全新未使用"]
SWATCHED_HINTS = ["仅试色", "试色一次", "试过一次"]


def detect_condition(rec):
    explicit = (rec.get("condition") or "").lower()
    if explicit in CONDITION_RANK:
        return explicit
    blob = f"{rec.get('title','')} {rec.get('text','')}"
    if any(k in blob for k in BAD_CONDITION):
        return "bad"
    if any(k in blob for k in SWATCHED_HINTS):
        return "swatched"
    if any(k in blob for k in SEALED_HINTS):
        return "sealed"
    if "95新" in blob or "95 新" in blob:
        return "95"
    if "用过" in blob or "八成" in blob or "九成" in blob:
        return "used"
    return "unknown"


def detect_evidence(rec):
    explicit = (rec.get("evidence") or "").upper()
    if explicit in ("T1", "T2", "T3"):
        return explicit
    blob = f"{rec.get('title','')} {rec.get('text','')}"
    if "先验后买" in blob or "验货中心" in blob:
        return "T1"
    if "得物" in blob and "已验" in blob:
        return "T2"
    if any(k in blob for k in ("订单截图", "小票", "发票", "采购凭证", "批号实拍")):
        return "T3"
    # A description claim is explicitly not evidence
    if "可走验货宝" in blob or "支持验货" in blob:
        return "claim_only"
    return "none"


def score(rec, band):
    """Return (verdict, blocking_reasons, notes, condition, evidence, flag_count)."""
    fails, notes = [], []
    blob = f"{rec.get('title','')} {rec.get('text','')}".lower()
    price = rec.get("price")

    for group, words in NOISE.items():
        hits = [w for w in words if w in blob]
        if hits:
            fails.append(f"noise:{group}({','.join(hits)})")

    flags = [w for w in RED_FLAGS if w in blob]
    if len(flags) >= 2:
        fails.append(f"red_flags:{len(flags)}({','.join(flags)})")
    elif len(flags) == 1:
        notes.append(f"red_flag:1({flags[0]}) needs proof")

    cond = detect_condition(rec)
    ev = detect_evidence(rec)

    if cond == "bad":
        fails.append("condition:below_gate")
    if ev == "claim_only":
        fails.append("evidence:description_claim_only")

    # condition x evidence gate
    if cond in ("95", "used") and ev != "T1":
        fails.append("gate:used_needs_inspection")
    if cond in ("sealed", "swatched") and ev in ("none", "claim_only"):
        fails.append("gate:new_needs_proof")
    if cond == "unknown" and ev in ("none", "claim_only"):
        fails.append("gate:unknown_condition")

    # price sanity — informational unless it tripped a threshold
    if band and isinstance(price, (int, float)):
        floor, ceil, retail = band
        if price < floor * 0.7:
            fails.append(f"price:{price}<{floor * 0.7:.0f}(70% of floor)")
        elif price > retail * 0.8:
            notes.append("price:near_retail")
        elif floor <= price <= ceil:
            notes.append("price:in_band")
        else:
            notes.append("price:outside_band")

    verdict = "DROP" if fails else "PASS"
    if not fails and notes:
        verdict = "REVIEW" if any(n.startswith("red_flag") or n == "price:near_retail"
                                  for n in notes) else "PASS"
    return verdict, fails, notes, cond, ev, len(flags)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--category", default=None, choices=sorted(BANDS))
    ap.add_argument("--max-price", type=float, default=None)
    ap.add_argument("--min-price", type=float, default=None)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    with open(args.path, encoding="utf-8") as fh:
        data = json.load(fh)

    band = BANDS.get(args.category) if args.category else None
    out = []
    for rec in data:
        price = rec.get("price")
        if args.max_price is not None and isinstance(price, (int, float)) and price > args.max_price:
            continue
        if args.min_price is not None and isinstance(price, (int, float)) and price < args.min_price:
            continue
        verdict, fails, notes, cond, ev, nflags = score(rec, band)
        out.append({
            "id": rec.get("id"),
            "title": rec.get("title", "")[:60],
            "price": price,
            "verdict": verdict,
            "condition": cond,
            "evidence": ev,
            "red_flags": nflags,
            "blocking": fails,
            "notes": notes,
            "url": rec.get("url") or (f"https://www.goofish.com/item?id={rec.get('id')}"
                                     if rec.get("id") else None),
        })

    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return

    order = {"PASS": 0, "REVIEW": 1, "DROP": 2}
    out.sort(key=lambda r: (order[r["verdict"]], r["price"] or 1e9))
    counts = {k: sum(1 for r in out if r["verdict"] == k) for k in order}
    print(f"{len(out)} listings -> PASS {counts['PASS']} / REVIEW {counts['REVIEW']} / DROP {counts['DROP']}\n")
    for r in out:
        tag = {"PASS": "[PASS]", "REVIEW": "[REVIEW]", "DROP": "[DROP]"}[r["verdict"]]
        print(f"{tag} ¥{r['price']} {r['title']}")
        print(f"       condition={r['condition']} evidence={r['evidence']} red_flags={r['red_flags']}")
        parts = [f"block: {x}" for x in r["blocking"]] + [f"note: {x}" for x in r["notes"]]
        if parts:
            print(f"       {'; '.join(parts)}")
        if r["url"]:
            print(f"       {r['url']}")
        print()


if __name__ == "__main__":
    sys.exit(main())
