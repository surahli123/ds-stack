## Answer
Headline: 46.0% (95% interval 45.9% to 46.2%)
Search CTR for 2026-10-05 to 2026-10-11 was 46.0% on external (real user) traffic, using searches with at least one click divided by searches. [measured]
- Observed: 46.05% (45.93% to 46.17%) on external traffic. All traffic, with bots and internal included, gives 41.4%. [measured]
- Adjusted: not computed (there is no comparison or confounder to adjust for. This is a single-week level.)
- Causal effect: not identified (this is a descriptive level, not a change. A prior-week or experiment comparison would be needed.)

## What it means for the weekly business review
Report 46.0% and say that it excludes bots and internal traffic. The interval is about ±0.1 pp wide. The definition choice moves the number by about 5 pp (41.4% with bots included, 46.0% without, and 64.5% for clicks per search), which is far more than the sampling noise.

## Why we believe it
- Alternatives considered:
  - Bot traffic deflating CTR: ruled in as a real effect. Bots have a ~2.0% CTR and make up ~7% of searches, which pulls the all-traffic figure down to 41.4%. I excluded them. [measured]
  - Internal traffic: excluded. Its CTR is ~67%, so it would inflate the figure (47.1% with internal included and bots excluded). It is staff usage, not customers. [inferred]
  - Platform mix: ruled out. Desktop (46.06%) and mobile (46.04%) are nearly identical. [measured]
  - Different CTR definitions: not ruled out. Clicks per search (64.5%) or clicks per search-with-results (50.1%) would give different numbers. The business owner needs to confirm which one the review uses. [guess]
- Checks run:
  - Date coverage: pass. The table has all 7 days for both platforms and all three traffic types, 42 rows in total.
  - Interval: flag. It is a binomial approximation that treats searches as independent. Day-level clustering could widen it slightly.
  - Reconciliation against a dashboard: could not run. No dashboard or metrics.json was available.
  - The repo's ds-mode tools and checks: skipped. I queried the data directly with Python.

## Caveats, and what would change the answer
- The definition of CTR and the traffic filter are my assumptions. Including bots gives 41.4%.
- The interval ignores correlation within a day.
- There is no prior-week data here, so I can't say whether 46.0% is up or down.

## Provenance
- Metric: 100 × sum(searches_with_click) / sum(searches), filtered to traffic_type='external'. This definition is stated here [guess]. There is no metrics.json.
- Data: search_daily_v, 2026-10-05 to 2026-10-11, which is the full week.
- Reconciled: not done (no dashboard or source to compare against).
- Queries and checks: ad hoc Python/SQLite queries run in the session. They were not logged to a file.