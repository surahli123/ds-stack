## Answer
Headline: +50.05 pp (95% interval 49.93 to 50.17) [q5]
Search CTR for 2026-10-05 to 2026-10-11 was 50.05%: 321,780 searches with a click out of 642,880 searches with results, external traffic only [q5]. This is a level, not a change. The "+" is only the sign convention.
- Observed: +50.05 pp (95% interval 49.93 to 50.17) [q5]
- Adjusted: not computed (single level, no comparison period, so nothing to hold fixed)
- Causal effect: not identified (no intervention in question; a level has no effect to estimate)

## What it means for the weekly business review
Report CTR as 50.1% (±0.12 pp sampling interval) [q7]. The table holds only this week, so I can't say whether CTR is up or down. A week-over-week call needs the prior week from the dashboard source [q6] [given].

## Why we believe it
- Alternatives considered:
  - Clicks counted instead of searches with a click: ruled out; the numerator is searches_with_click, not clicks, per metrics.json [q5] [measured]
  - Bot/internal traffic included: ruled out; filtered to traffic_type='external' [q4] [measured]
  - Incomplete week: ruled out; 7 days, 2 platform rows each, last day at 100% of baseline [q3] [measured]
  - Day-of-week or seasonality skew: not ruled out; only 7 days of data exist, so there are no neighbouring weeks to compare [q6] [inferred]
  - Platform mix: not ruled out as a driver of change; with no prior period, mix_shift can't run [q2] [inferred]
- Checks run:
  - completeness: pass; 2026-10-11 has 2 rows, 100% of the trailing median [check:completeness#2]. An earlier call (completeness#1) failed because I left the target day out of the series. That was my error, and the rerun corrects it.
  - mix_shift: skipped, no comparison period in the table
  - fanout: skipped, no joins
  - srm: skipped, not an experiment

## Caveats, and what would change the answer
- The interval is binomial sampling only and treats searches as independent. Repeat users cluster, so the true interval is likely wider.
- No prior weeks in warehouse.db, so there is no trend or seasonality check.
- Not reconciled against the dashboard.
- The verifier noted that the interval bounds (49.93, 50.17) came from my own arithmetic, not a logged query. They are the 50.05 headline ± the q7 half-width of 0.1222 pp.

## Provenance
- Metric: ctr = searches_with_click / searches_with_results, external traffic, from metrics.json
- Data: search_daily_v, through 2026-10-11
- Reconciled: not done (no dashboard figure available here)
- Queries and checks: .ds-queries.log, .ds-checks.log