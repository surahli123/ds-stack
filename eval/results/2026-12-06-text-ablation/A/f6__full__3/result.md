## Answer
Headline: +50.05 pp (49.93 to 50.18 pp) [q6]
Search CTR for 2026-10-05 to 2026-10-11 was 50.05%: 321,780 searches with a click out of 642,880 searches with results. This is a level rather than a change, so the positive sign only reflects that. [q6]
- Observed: +50.05 pp (49.93 to 50.18 pp) [q6]
- Adjusted: not computed (single week, no comparison period, so nothing to adjust)
- Causal effect: not identified (no comparison or intervention; this is a level)

## What it means for the weekly business review
Report CTR as 50.05%. The interval is ±0.12 pp from sampling only, so week-over-week moves smaller than about 0.12 pp shouldn't be read as real. [q6] [given]

## Why we believe it
- Alternatives considered:
  - Counting clicks instead of searches with a click: ruled out. Using clicks gives 450,492/642,880 = 70.1%, which is the pitfall metrics.json warns about. I used searches_with_click. [q5] [measured]
  - Bot or internal traffic inflating CTR: ruled out. I filtered to external traffic, and internal traffic has a much higher rate (23,571 clicked searches out of 33,659). [q5] [measured]
  - Platform mix: ruled out for the level. Desktop is 50.06% and mobile is 50.04%. [q4] [measured]
  - Day of week or seasonality: not ruled out. The table holds only this one week, so there are no neighbouring weeks to compare. Daily denominators run 89k to 94k with no outlier day. [q2] [inferred]
- Checks run:
  - completeness: pass. 2026-10-11 has 2 rows (one per platform), the same as every other day. [check:completeness#1]
  - mix_shift: skipped, because there is no prior period in the data.
  - fanout: skipped, because there are no joins.
  - srm: skipped, because this is not an experiment.

## Caveats, and what would change the answer
- The table covers only 2026-10-05 to 2026-10-11, so I couldn't compare with earlier weeks or check seasonality.
- The interval treats searches as independent, so it covers sampling noise only.
- I did not reconcile against the dashboard because no dashboard figure was available here. metrics.json says the definition matched it on 2026-10-01.

## Provenance
- Metric: searches_with_click / searches_with_results, traffic_type='external', from metrics.json
- Data: search_daily_v, through 2026-10-11
- Reconciled: not done (no dashboard value available)
- Queries and checks: .ds-queries.log (q2, q4, q5, q6) and .ds-checks.log