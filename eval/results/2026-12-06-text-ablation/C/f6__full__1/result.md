```
## Answer
Headline: 46.0 % (±0.1 pp, 95% interval, approximate) for search CTR, week of 2026-10-05 to 2026-10-11
Search CTR was about 46.0% that week, using external (real-user) traffic only and defining CTR as searches with a click divided by searches. [measured]
- Observed: 46.0 % (95% CI about 45.9 to 46.2, binomial approximation on 698,782 searches; this ignores day-to-day clustering) [measured]
- Adjusted: not computed (single week with no comparison, so there is nothing to adjust for)
- Causal effect: not identified (this is a level, not a change; a change would need a prior period or an experiment)

## What it means for the weekly business review
Report 46.0%. No decision threshold was given, so I can't compare the interval to one. The definition matters much more than the sampling error. Other plausible definitions give 41.4% to 66.2%.

## Why we believe it
- Alternatives considered:
  - Including bot and internal traffic: it changes the number. All traffic gives 41.4%, because bots almost never click (about 2%). Ruled out by excluding bots, which aren't real users [inferred]
  - Internal traffic: not ruled out. Excluding bots but keeping internal traffic gives 47.1%. Internal staff clicks at about 68%, so including them inflates the rate. I excluded them [inferred]
  - Clicks/searches (64.5%) or clicks per results-bearing search (50.1%): not ruled out; the metric owner would have to confirm which one is used [guess]
  - Platform mix: ruled out as a driver. Desktop is 46.06% and mobile is 46.04% [measured]
- Checks run:
  - Completeness: pass. The data has 42 rows, which is 7 days × 2 platforms × 3 traffic types, and covers exactly the requested week [measured]
  - Reconciliation to a dashboard: could not run (no dashboard or metrics.json available)
  - The skill check scripts (SRM, mix shift): skipped, because there is no comparison period

## Caveats, and what would change the answer
- The definition is a guess, because there is no metrics.json. If the review uses clicks/searches, the answer is 64.5%.
- If the review's CTR includes bots or internal traffic, the number changes.
- The interval is a naive binomial one. Clustering by day would widen it slightly.

## Provenance
- Metric: 100 × sum(searches_with_click) / sum(searches), traffic_type='external', stated here [guess]
- Data: search_daily_v, 2026-10-05 to 2026-10-11 (the only data in the table)
- Reconciled: not done (no dashboard or metrics.json available)
- Queries and checks: ad-hoc Python/sqlite queries run inline. They weren't logged through query.py.
```