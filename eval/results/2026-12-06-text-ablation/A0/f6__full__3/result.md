## Answer
Headline: 50.05 % (49.93 to 50.18) [q4, q6]
Search CTR for 2026-10-05 to 2026-10-11 was 50.05%, external traffic only: 321,780 searches with a click out of 642,880 searches with results. [q4]
- Observed: 50.05 % (49.93 to 50.18) [q4, q6]
- Adjusted: not computed (a level was asked for, not a change, so there is nothing to adjust)
- Causal effect: not identified (this is a level, not an effect of anything)

## What it means for the weekly business review
Report 50.05% as the week's CTR; the interval is 49.93 to 50.18, and no decision threshold was given. [q6]

## Why we believe it
- Alternatives considered:
  - Clicks counted instead of searches with a click: ruled out because the metric uses searches_with_click, not clicks [q4] [measured]
  - Day-of-week or one odd day: ruled out because daily CTR stays between 49.87% and 50.17% and daily volume between 89,336 and 94,255 [q2] [measured]
  - Platform difference: ruled out because desktop is 50.06% and mobile is 50.04% [q3] [measured]
  - Seasonality versus other weeks: not ruled out; the warehouse holds only this week, so other weeks would decide it [q5] [inferred]
- Checks run:
  - completeness: pass last day is 102% of the trailing-day median [check:completeness#1]
  - mix_shift: skipped, only one week is in the data, so there is no change to decompose [q5]

## Caveats, and what would change the answer
- The interval is a simple binomial one that ignores day-to-day clustering.
- The warehouse has only this week, so no prior-week comparison is possible.

## Provenance
- Metric: searches_with_click / searches_with_results, traffic_type='external', from metrics.json
- Data: search_daily_v, through 2026-10-11
- Reconciled: not done (no dashboard figure for this week was available)
- Queries and checks: .ds-queries.log and .ds-checks.log
- Verified: verify_readout: pass (19 numbers on 7 lines; 5 queries, 1 checks, 0 given, 0 not found in their source); ds-verify: unverified (0 fail, 1 could not verify, 0 warn, 17 pass)