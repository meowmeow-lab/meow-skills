---
name: meow-xianyu-deal-hunter
description: Finds genuinely safe second-hand deals on Xianyu (闲鱼 / goofish.com) and returns an order-ready shortlist with the evidence behind each pick. Triggers on 闲鱼, 淘二手, 捡漏, 盯降价, 帮我盯着这个, 这个价能不能砍, 值不值得买, 这个卖家靠不靠谱, 验货宝, 二手, or any request to judge or track a used listing. Covers search construction, listing harvest, seller-profile vetting, condition and evidence gating, price anchoring, dedupe across runs, and negotiation scripts, clothing and electronics checks, and on-platform purchase and delivery advice. Not for new retail shopping, auctions, or graded-card marketplaces.
---

# Xianyu deal hunter

Output is a short list of listings that are safe to buy, each with the evidence that let it through. The failure mode this skill exists to prevent: recommending a cheap listing that turned out to be a merchant restock or a repackaged fake.

## Route by intent

| The user is asking | Read |
|---|---|
| Is this listing safe / can I buy it | `references/conditions.md` |
| Is this price fair / should I negotiate | `references/pricing.md` |
| Can I trust this seller | `references/seller-vetting.md` |
| Cut the junk out of a search result | `references/screening.md` |
| Check clothing or a phone / electronics | `references/category-checks.md` alongside `references/conditions.md` |
| What to ask before paying / how to record unboxing and inspect delivery | `references/transaction.md` |
| Give me the list / don't repeat yesterday | `references/output.md` |
| A pass broke, results look wrong, login seems dead | `references/gotchas.md` — read this first |

Everything below the routing table is judgement, not procedure. How you drive the browser depends on the runtime you are in; the rules do not.

## Non-negotiables

- **Evidence is on the page, not in the description.** `支持验货宝` in seller text is a claim, not a marker. Only `先验后买` / `验货中心` on the item page counts.
- **Condition and proof gate.** For cosmetics and other items under the default gate, used ≤ 95% needs an inspection marker and sealed needs first-hand proof. For clothing and electronics, apply the category-specific gate.
- **Seller profile before any recommendation.** Prefer personal listings. If the profile is unavailable, mark the seller as unverified and keep the item in review. A seller's profile and price never substitute for item evidence.
- **Cap the pass at 3 pages with ~2s between them.** Account survival beats one extra candidate.
- **Keep communication and transactions on Xianyu.** Reject off-platform payment requests. The user handles seller contact, purchase, receipt confirmation, and QR login.

## Setup

Persistent preferences live in `config.json` next to this file (`config.example.json` shows the shape): watch categories, brand whitelist, price ceilings, regions to skip, condition floor.

If `config.json` is absent, ask the user for the two or three things that actually change filtering — not a full interview — then write it. On later runs, read it instead of re-asking.

## Memory

Append one line per recommended item to `.state/history.log` (`itemId | price | YYYY-MM-DD | verdict`). Read it before emitting a list: only items that are **newly listed or cheaper than the logged price** may be pushed. Repeating yesterday's candidates is the fastest way to make the channel ignored.

## Filter offline when you can

`scripts/dealfilter.py` scores harvested cards without touching the network, and prints the blocking reason for every rejection. Use it when there are more than ~10 survivors, or when the user wants to see why something was dropped. Treat script output as card-level triage. Check the seller profile, item-page evidence and relevant category rules before recommending any candidate. Where the script and references disagree, follow the references.

## Tuning this skill

When a recommendation turns out wrong, add one line to `references/gotchas.md`. That file is the highest-value part of this skill; keep it growing and keep it specific.

## Boundaries

No login bypass, no SMS automation, no bulk harvesting of seller pages, no republishing of seller personal data. If a request needs those, say why it can't be done rather than finding a workaround.
