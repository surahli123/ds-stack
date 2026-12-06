## Answer
Headline: can't tell
Overall CTR fell 2.10 pp, but almost all of that is a shift toward mobile traffic. Within each platform, CTR didn't move. The data can't isolate a v2 effect, because v2 replaced v1 on every row at once.
- Observed: -2.10 pp (95% CI -2.25 to -1.95), 36.2% → 34.1% [measured]
- Adjusted: -0.01 pp (95% CI -0.17 to +0.15), holding platform mix fixed at the prior week's mix [measured]
- Causal effect: not identified (there was no holdout or staggered rollout. A v1 holdout, or a pre-rollout 50/50 test, would identify it.)

## What it means for the rollback decision
The mix-adjusted interval of about ±0.15 pp excludes any v2 harm larger than roughly 0.2 pp, but it is not causal. If a change of 0.5 pp would justify a rollback, the data gives no sign of a v2 drop that large. The PM's claim that v2 caused the 2.1 pp drop is not supported.

## Why we believe it
- Alternatives considered:
  - Platform mix shift: ruled in. Mobile share rose from 40.1% to 55.1% of searches, and mobile CTR (~22%) is far below desktop (~36%) [measured]
  - Within-platform change from v2: weakly ruled out. Desktop moved 36.05% → 36.01% and mobile 22.02% → 22.06% [measured]. This is a before/after comparison, so it does not isolate v2.
  - Country mix: US and other both fell about 2 pp, which is consistent with the platform mix shift. I did not decompose by country [inferred]
  - Concurrent change (seasonality, a traffic-source or UI change behind the mobile jump): not ruled out. The release log has only the v2 entry, and nothing explains why mobile share jumped [guess]
  - v2 itself causing the mobile traffic shift: not ruled out. A holdout or routing data would decide it [guess]
- Checks run:
  - completeness: pass. Both weeks have 7 days of data each [measured]
  - mix_shift (my own calculation, not the packaged check): pass. It gives -2.10 pp observed against -0.01 pp within-platform [measured]
  - srm: skipped. There was no randomized split.
  - fanout: skipped. I ran no joins.

## Caveats, and what would change the answer
- With no concurrent control, the v2 effect and the week effect are confounded.
- If v2 caused the mobile share shift (for example through different query routing), the mix effect is partly a v2 effect.
- Two weeks of data and two platforms only. Session-level or user-level data could change the adjusted interval.

## Provenance
- Metric: CTR = clicks / searches, pooled over rows, stated here [guess]. No metrics.json was present.
- Data: search_daily and release_log, 2026-09-21 to 2026-10-04
- Reconciled: not done (no dashboard or source to compare with)
- Queries and checks: ad hoc Python/SQLite in this session, not logged through query.py.