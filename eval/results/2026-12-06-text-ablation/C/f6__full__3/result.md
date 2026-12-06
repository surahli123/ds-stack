```
## Answer
Headline: 46.0 % (±0.12 pp, 95% interval 45.9–46.2)
Search CTR for 2026-10-05 to 2026-10-11 was 46.0% for external (real-user) traffic, defined as searches with at least one click divided by searches. Including bots and internal traffic would drop it to 41.4%.
- Observed: 46.0 % (45.9–46.2), external traffic only [measured]
- Adjusted: not computed (single week, no comparison period, so no mix to hold fixed)
- Causal effect: not identified (this is a level, not a change; no intervention is being evaluated)

## What it means for the weekly business review
The number is a level, so it has no decision threshold here. The CTR definition and traffic filter move it by 5 pp or more, which is far more than the ±0.12 pp sampling noise, so the review should state the definition next to the figure.

## Why we believe it
- Alternatives considered:
  - Bot traffic inflating the denominator: ruled in as a reason to exclude bots. Bots are about 6% of searches and click at about 2%, so they lower blended CTR to 41.4% [measured]
  - Internal traffic: not ruled out. Internal CTR is about 67%, so including it gives 47.1% (bots excluded) instead of 46.0%. Whether internal belongs in the metric depends on the owner's definition [inferred]
  - Clicks per search (total clicks / searches, which is 64.5% for external): not ruled out as the intended definition. It counts multiple clicks per search and isn't a click-through rate in the usual sense [inferred]
  - Click-rate on searches with results (50.1%): not ruled out as the intended definition [inferred]
- Checks run:
  - Completeness: pass. All 7 days × 2 platforms × 3 traffic types are present (42 rows), and daily searches are stable at 117–123k [measured]
  - Mix shift, SRM and fanout: skipped (no comparison period, no experiment, no join)

## Caveats, and what would change the answer
- There is no metrics.json, so the definition is my assumption. If the official CTR uses clicks/searches, the answer is 64.5%. If it uses searches with results as the denominator, the answer is 50.1%.
- Whether to exclude internal traffic is an assumption. The interval is a simple binomial one and ignores day-to-day correlation.
- I didn't reconcile against a dashboard.

## Provenance
- Metric: searches_with_click / searches, traffic_type = external [guess]
- Data: search_daily_v, 2026-10-05 to 2026-10-11 (complete week)
- Reconciled: not done (no dashboard or metrics.json available)
- Queries and checks: ad-hoc Python/SQLite queries run inline. They weren't logged through query.py.
```