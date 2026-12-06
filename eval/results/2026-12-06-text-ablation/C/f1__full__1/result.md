```
## Answer
Headline: +0.00 pp (-0.15 to +0.15 pp)
Overall CTR fell about 2.1 pp, but nearly all of that is a shift in traffic toward mobile. Within each platform and country, v2 CTR is the same as v1.
- Observed: -2.10 pp (30.42% → 28.32%) [measured]. I didn't compute an interval for the raw change.
- Adjusted: +0.003 pp (-0.15 to +0.15 pp), holding platform × country fixed at the week-2 traffic mix. Mix shift accounts for -2.10 pp. [measured]
- Causal effect: not identified. There was no concurrent v1 control, because v2 went to 100% on 09-28. The adjusted number is a before/after comparison within segments, so it is the best available estimate rather than a causal one.

## What it means for the rollback decision
The v2 effect is within ±0.15 pp of zero, so the data don't support rolling back to recover the 2.1 pp drop. Unless a v2 effect smaller than about 0.15 pp would change the decision, keep v2 and look into why mobile share jumped.

## Why we believe it
- Alternatives considered:
  - Traffic mix shift (mobile share 36% → 55%): ruled in. Desktop CTR is about 35–37% and mobile is about 21–23%, and the reweighting gives -2.10 pp. [measured]
  - A concurrent change that coincided with v2 and drove the mobile surge (an app release, a marketing push, or a logging change): not ruled out. release_log lists only the v2 rollout, so someone would need to check with the mobile and marketing teams. [inferred]
  - Another v2 effect hidden inside the segments, such as a mobile-only effect: ruled out. Every platform × country cell is flat to within 0.1 pp. [measured]
  - Seasonality or week-over-week noise: not ruled out, since there is only one week on each side. Earlier weeks would decide it. [inferred]
- Checks run:
  - Segment-level CTR in both weeks: pass. All four cells are unchanged.
  - Two-week-only before/after design: flag. v1 and v2 never overlap in any segment, so ranker is confounded with date.
  - Daily CTR stability within each week: pass. Daily v1 CTR runs 30.1–30.8% and v2 runs 28.1–28.6%. The step happens at the rollout date, and that step is the mix shift.

## Caveats, and what would change the answer
- The interval uses a binomial approximation at the segment level. It ignores day-level clustering.
- If the mobile share jump was caused by v2 itself (for example, v2 changes who searches), the adjusted figure would understate v2's impact. That seems unlikely, but I haven't ruled it out.
- Only 2 weeks of data and 4 segments were used. I didn't run the ds-mode checks or the verify tools.

## Provenance
- Metric: CTR = sum(clicks)/sum(searches), stated here [guess]. There is no metrics.json.
- Data: search_daily and release_log, 2026-09-21 through 2026-10-04.
- Reconciled: not done (no dashboard or source to compare against).
- Queries and checks: not logged to a file. They were run as inline Python against warehouse.db, and I didn't use query.py.
```