# Synthetic fixtures — no real listings

Every `id` here is fake (`9990000000xxx`). The titles, sellers and descriptions
are written to exercise specific rules, not copied from the platform. If you
harvest real listings for your own testing, keep them out of the repo — they
contain other people's personal data (see `.gitignore`).

Run:

```bash
python3 skills/meow-xianyu-deal-hunter/scripts/dealfilter.py examples/listings.json
```

Compare against `expected-output.txt`. If a rule changes in
`skills/meow-xianyu-deal-hunter/references/pricing.md` and `conditions.md`, update both this fixture and the expected output in the same
commit — the diff is the review of the rule change.

| # | Exercises |
|---|---|
| 1 | swatched + first-hand proof → pass, price in band |
| 2 | sealed + "friend's gift" + stock images → proof gate |
| 3 | 95% used + inspection marker → pass |
| 4 | three red flags + used without inspection → drop |
| 5 | typo counterfeit (花枝晓) + no proof → drop |
| 6 | UD single, sealed, flagship order, expiry 2027 → pass |
| 7 | rental keywords → drop |
| 8 | 95% used, receipt only → fails the inspection gate |
| 9 | pan-hit condition + description-only inspection claim → drop |
