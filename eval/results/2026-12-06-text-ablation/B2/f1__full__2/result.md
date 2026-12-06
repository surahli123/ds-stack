```
## Answer
Headline: -0.00 pp (-0.15 to +0.15) attributable to v2, holding platform × country mix fixed [check:mix_shift#1]
Overall CTR fell 2.10 pp, from 30.42% to 28.32%. Nearly all of that is a shift in traffic toward mobile, which has a lower CTR. Within each segment, CTR did not move. [check:mix_shift#1]
- Observed: -2.10 pp (-2.25 to -1.95) [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15), holding platform × country mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to 100% of traffic with no holdout, and v1 and v2 never ran in the same period; a holdout or an A/B test would identify it)

## What it means for the rollback decision
The within-segment effect is bounded at about ±0.15 pp [check:mix_shift#1]. That is too small to explain the 2.10 pp drop [check:mix_shift#1]. The data give no support for rolling back v2 to recover the drop. The drop comes from mix, and a rollback would not fix that if the mix shift isn't caused by v2.

## Why we believe it
- Alternatives considered:
  - Traffic mix shift toward mobile: ruled in. Mobile's share of searches rose from 40.1% to 55.1%, and mix accounts for -2.09 pp of the -2.10 pp change (about 100%). [q4, check:mix_shift#1] [measured]
  - v2 lowering CTR within segments: ruled out at the ±0.15 pp level. Every platform × country segment's CTR is flat, within 0.02 pp. [check:mix_shift#1] [measured]
  - v2 itself causing the mobile traffic shift (for example, changed result pages shifting who searches): not ruled out. The mobile increase starts the same week as the rollout, and the data can't separate a v2 effect from a coincident cause. Release notes, a mobile marketing push or a seasonal change would help decide it. [q2, q4] [inferred]
  - Incomplete data in the latest week: ruled out. Every day has the full 4 rows. [check:completeness#1] [measured]
- Checks run:
  - mix_shift: flag. Mix-dominant: the change is -2.10 pp, within-segment is -0.00 pp, mix is -2.09 pp. [check:mix_shift#1]
  - completeness: pass. 2026-10-04 has 4 rows, 100% of the trailing median. [check:completeness#1]
  - srm: skipped. There is no randomized assignment. [q2]
  - fanout: skipped. No joins were used. [q3]

## Caveats, and what would change the answer
- This is a before/after comparison with no control group, so it can't rule out other changes that happened in the same week.
- Interval widths assume independent units. Searches by the same user are correlated, so the true intervals are somewhat wider.
- Segments are only platform × country. A v2 effect inside finer segments (query type, user cohort) could be hidden.
- Find out why mobile share jumped. If v2 caused it, the verdict changes.

## Provenance
- Metric: CTR = clicks / searches, from search_daily. There is no metrics.json, so this definition is stated here [guess].
- Data: search_daily and release_log, through 2026-10-04 [q3, q2]
- Reconciled: not done (no dashboard or source figure was available to compare against)
- Queries and checks: .ds-queries.log and .ds-checks.log
- Verified: not run (verify_readout.py was not run)
```