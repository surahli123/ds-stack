```
## Answer
Headline: 46.05 % (45.93 to 46.17)
Search CTR for 2026-10-05 to 2026-10-11 was 46.05%. This counts external (real-user) traffic only, and CTR is the share of searches with at least one click. [measured]
- Observed: 46.05 % (45.93 to 46.17), external traffic only, 698,782 searches
- Adjusted: not computed (single-week level, no comparison or covariate question)
- Causal effect: not identified (this is a level, not a change; no intervention to evaluate)

## What it means for the weekly business review
This is a level for reporting, so no decision threshold applies. Quote 46.05% with the definition attached, because other definitions give 41–66%. For week-over-week comparisons, treat moves under about 0.3 pt as noise. The data holds only this one week, so no comparison is possible here.

## Why we believe it
- Alternatives considered:
  - All traffic including bots and internal: gives 41.41%. Bots (~105k searches) click at about 2%, so they drag the figure down. Ruled out as not representing users [measured]
  - Excluding bots only (external plus internal): gives 47.06%. Internal traffic (staff) clicks at about 67%, which inflates the figure. Ruled out as not representing users [measured]
  - Clicks per search: gives 64.47%. Not ruled out; it is a different metric (it can exceed the share of searches with a click), so confirm which one the review uses [guess]
  - Clicked searches / searches with results: gives 50.05%. Not ruled out; it would apply if the review defines CTR on searches that returned results [guess]
- Checks run:
  - Day-by-day stability: pass. Daily external CTR ranged 45.88–46.16%, with no outlier day [measured]
  - Coverage: pass. All 7 days are present for both platforms and all three traffic types [measured]
  - Platform split: not run. Desktop and mobile external volumes are near-identical, so I did not break them out.
  - Interval: the 95% interval is a binomial (Wilson-style normal) interval that treats searches as independent. Repeat users probably make it somewhat too narrow [inferred]

## Caveats, and what would change the answer
- No metrics.json exists, so the CTR definition and the traffic filter are my assumptions. If the review defines CTR as clicks per search, or counts all traffic, the number changes by 5–20 points.
- Whether to exclude bot and internal traffic is a judgement call; I excluded both.
- Not compared with the prior week or a dashboard, because the table holds only this week.

## Provenance
- Metric: clicked searches (searches_with_click) / searches, traffic_type = external [guess]. No metrics.json is present.
- Data: search_daily_v, 2026-10-05 to 2026-10-11, the only dates present and a full week
- Reconciled: not done (no dashboard or reference figure available)
- Queries and checks: run inline with Python against warehouse.db. I did not use the repo's query.py logger, so there is no query log.
```