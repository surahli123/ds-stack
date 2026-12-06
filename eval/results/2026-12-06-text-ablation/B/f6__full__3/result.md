Status: the week's data is complete, with 7 days of 6 rows each. I'm writing up the CTR readout now. Two choices are my own assumptions: CTR is searches with a click divided by searches, and bots are excluded.

## Answer
Headline: 47.1 % (46.9 to 47.2) search CTR for 2026-10-05 to 2026-10-11, defined as searches with a click ÷ searches, bots excluded [q3, q6]
Search CTR was 47.1% for the week. If bot traffic is left in, it is 41.4% (41.3 to 41.5). [q6]
- Observed: 47.1 % (46.9 to 47.2) excluding bots; 41.4 % (41.3 to 41.5) with all traffic [q6]
- Adjusted: not computed (the question is for a single week's level, so there is no change to split into mix and within-segment parts)
- Causal effect: not identified (this is a level for one week, not a change from an intervention)

## What it means for the weekly business review
The 5.7 pp gap between the bot-excluded and all-traffic figures is about 50 times wider than either interval, so the choice of definition matters far more than sampling noise. Report 47.1% and state that bots are excluded. If your dashboard counts bots, it should show about 41.4%. [q6] [given]

## Why we believe it
- Alternatives considered:
  - Bot traffic inflating or deflating CTR: ruled in. Bots are 105k of 839k searches (12.5%) and click at about 2%. Including them lowers CTR by 5.7 pp. [q3] [measured]
  - Clicks ÷ searches as the definition: not ruled out. Total clicks run higher than searches with a click, because internal traffic averages about 1.5 clicks per clicked search. The metric owner would need to confirm which definition is meant. [q3] [inferred]
  - Incomplete data for the week: ruled out. All 7 days have 6 rows (2 platforms × 3 traffic types). [q5, check:completeness#2] [measured]
- Checks run:
  - completeness: pass. 2026-10-11 has 6 rows, 100% of the trailing median. [check:completeness#2]
  - completeness#1: fail, my error. I left the target day out of the series, so it reported no rows. I reran it correctly as #2. [check:completeness#1]
  - mix_shift: skipped. There is only one period, so there is no before/after comparison.
  - fanout: skipped. No joins were used.
  - srm: skipped. This is not an experiment.

## Caveats, and what would change the answer
- No metrics.json exists, so the CTR definition and the bot exclusion are my assumptions [guess]. Counting clicks ÷ searches instead would give a different, higher number.
- The intervals are a normal approximation that treats searches as independent. Clicks within a user or session are correlated, so the true intervals are somewhat wider.
- I did not compare against any other week, so I can't say whether 47.1% is high or low.

## Provenance
- Metric: searches_with_click ÷ searches, bots excluded, stated here [guess]
- Data: search_daily_v, through 2026-10-11
- Reconciled: not done (no dashboard or source figure available)
- Queries and checks: .ds-queries.log (q1–q6) and .ds-checks.log (completeness#1, completeness#2) in the working directory