## Answer
Headline: 50.05 % (49.93 to 50.18) [q2][q4]
Search CTR for 2026-10-05 to 2026-10-11 was 50.05%. That is 321,780 searches with a click out of 642,880 external searches that returned results. [q2]
- Observed: 50.05 % (49.93 to 50.18) [q2][q4]
- Adjusted: not computed (this is a level for one week, not a change, so there is nothing to adjust)
- Causal effect: not identified (no change or intervention is being measured)

## What it means for the weekly business review
Report CTR as 50.05%. The ±0.12 pp interval is narrower than the 0.1 pp tolerance of the dashboard match, so it can't distinguish values that differ by less than about 0.1 pp. No decision threshold was given, so I can't say whether this level changes any decision. [q4] [given]

## Why we believe it
- Alternatives considered:
  - Counting `clicks` instead of `searches_with_click`: ruled out. Using `clicks` would inflate CTR, because the data shows more clicks than searches-with-click (for example, 32,663 clicks against 23,331 searches with a click on one desktop day). I used `searches_with_click`, as metrics.json specifies. [q1] [measured]
  - Using `searches` as the denominator: ruled out. metrics.json uses `searches_with_results`. [q1] [measured]
  - Bot and internal traffic: ruled out. Both are excluded by the `traffic_type = 'external'` filter. [q2] [measured]
  - Whether the week-over-week trend moved: not ruled out. The table only has rows from 2026-10-05, so I can't compare against the prior week. A comparison would need earlier weeks loaded. [inferred]
- Checks run:
  - completeness: pass 2026-10-11 has 6 rows, 100% of the trailing-day median. All 7 days have 6 rows each. [check:completeness#1]
  - mix_shift: skipped. This is a single-week level, with no before and after periods.
  - srm: skipped. This is not an experiment.
  - fanout: skipped. No joins were used.

## Caveats, and what would change the answer
- The interval is a binomial approximation that treats searches as independent. Repeated searches by the same user would widen it. [inferred]
- Only the one week is in the table, so completeness was judged on trailing days rather than on earlier weeks.
- If the review defines CTR differently, for example as clicks per search, the number changes.

## Provenance
- Metric: CTR is searches_with_click divided by searches_with_results, for external traffic, from metrics.json.
- Data: search_daily_v, through 2026-10-11.
- Reconciled: not done (metrics.json says the definition matched the dashboard on 2026-10-01, but I didn't compare this week against the dashboard).
- Queries and checks: .ds-queries.log (q1–q4; q4 is the interval, logged with `--pasted`) and .ds-checks.log (completeness#1).