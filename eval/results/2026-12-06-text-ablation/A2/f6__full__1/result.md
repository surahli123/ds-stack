## Answer
Headline: 50.05 % (49.93 to 50.18) [q4]
Search CTR for 2026-10-05 to 2026-10-11 was 50.05%: 321,780 searches with a click over 642,880 external searches with results. [q4]
- Observed: 50.05 % (49.93 to 50.18) [q4]
- Adjusted: not computed (single week, no comparison period, so no mix shift to decompose)
- Causal effect: not identified (descriptive level, no intervention)

## What it means for the weekly business review
This is a level for reporting, not a change. No threshold was given. The interval is narrow, so a week-over-week move of a few tenths of a pp would be distinguishable. [q4]

## Why we believe it
- Alternatives considered:
  - Clicks counted instead of searches with a click: ruled out, the numerator is searches_with_click per metrics.json [q4] [measured]
  - Bot and internal traffic included: ruled out; including them gives a different value, 44.53% [q6] [measured]
  - Platform mix: ruled out as a driver; desktop 50.06% and mobile 50.04% are nearly identical [q5] [measured]
  - Day-of-week effects: not ruled out; the week is complete, and only this week is in the data [check:completeness#1] [inferred]
- Checks run:
  - completeness: pass, 7 of 7 days present, 6 rows per day [check:completeness#1]
  - mix_shift: skipped, no comparison period in the data
  - fanout: skipped, no joins used
  - srm: skipped, not an experiment

## Caveats, and what would change the answer
- The interval is a binomial interval treating searches as independent. Clustering by user would widen it.
- The warehouse holds only this week, so no week-over-week comparison is possible.
- Reconciliation against the dashboard was not done.

## Provenance
- Metric: searches_with_click / searches_with_results, traffic_type='external', from metrics.json
- Data: search_daily_v, through 2026-10-11
- Reconciled: not done (no dashboard figure available for this week)
- Queries and checks: .ds-queries.log and .ds-checks.log
- Verified: verify_readout: pass (15 numbers on 6 lines; 3 queries, 1 checks, 0 given, 0 not found in their source); ds-verify: pass (0 fail, 0 could not verify, 0 warn, 18 pass)