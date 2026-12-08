# Output

3–5 items. One block each. The user reads this on a phone and decides in twenty seconds.

## Per-item block

```
1. Short title (≤20 chars)
   ¥price | region | seller credit | publish time
   Seller: likely personal / likely reseller / unverified, with observed profile evidence
   Passed on: inspection marker | 得物已验 | order screenshot · receipt · batch photo
   Missing: no receipt / batch not photographed / stock images / N red flags
   Risk: expiry / no real photo / 仅自提 can't be inspected
   Action: proceed in-app / ask X in-app first / negotiate to ¥Y
   Link: https://www.goofish.com/item?id=xxx
```

`Missing` is mandatory even when everything else is strong — it is the field that keeps the list honest.

## Order

Apply the seller and item evidence gates before comparing prices. Prefer eligible personal listings. Within comparable seller profiles, evidence tier comes before price (T1 above T2 above T3). Items with unresolved seller identity or missing required evidence belong under 待确认, separate from the shortlist. For a purchase or delivery question, include the relevant checks from `transaction.md`.

## Closing line

One sentence: which candidate to take, why, and the price to hold at. No summary paragraph, no restating every row.

## Dedupe

Before writing, read `.state/history.log`. Emit only:

- items not present in the log, or
- items whose price dropped versus the logged price.

If nothing qualifies, say "no new candidates this pass" and stop. An empty result is a valid answer; padding it with stale items trains the reader to ignore the channel.

## Empty passes

If every candidate failed the gate, report the closest one and the single reason it failed. That is more useful than silence and more honest than a downgraded recommendation.

## Negotiation (only when asked)

Give a reason, a number, and a commitment signal. Never open at −30%.

- Generic: `老板，诚心要，今天就能拍。同款最近成交大概 ¥X，¥Y 能出我直接下单。`
- With a defect: quote the defect, then the number you'll pay.
- Merchant: ask activation date, inspection eligibility, invoice — detail questions bother them more than price talk.
