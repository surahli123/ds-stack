## Answer
Headline: can't tell

Overall CTR fell about 2.1 pp, but that drop comes from a shift toward mobile traffic. CTR within each platform did not change, so the data show no sign that v2 caused the drop. Nothing here proves v2 had no effect.

- Observed: −2.10 pp (−2.25 to −1.95) [measured]. CTR went from 30.42% to 28.32%.
- Adjusted: −0.01 pp (−0.17 to +0.15), holding the platform mix fixed at the prior week's mix (60% desktop, 40% mobile) [measured]. Desktop CTR changed by −0.04 pp and mobile by +0.03 pp.
- Causal effect: not identified. Identifying it would take a holdout or a staggered rollout, where some traffic stayed on v1 during the same week. Ranker is perfectly confounded with week because v2 went to 100% of traffic at once.

## What it means for the rollback decision
Mobile share of searches rose from 40% to 55%. Mobile CTR is about 22% against about 36% on desktop, so that shift lowers overall CTR by about 2.1 pp by itself. The adjusted interval is tight around 0, from −0.17 to +0.15 pp. If the smallest harm worth a rollback is a few tenths of a pp, the data don't support rolling back on this evidence. This is an inference from the within-platform comparison, not a causal estimate.

## Why we believe it
- Alternatives considered:
  - Platform mix shift: ruled in as the driver of the drop. The mobile share rose and within-platform CTRs were flat [measured].
  - Country mix: US and other both fell about 2 pp, and country mix was steady, so I didn't treat it as the driver. This is a raw comparison with no adjustment [measured].
  - v2 changed CTR within a platform: not ruled out. The effect is within ±0.17 pp, but other week-over-week changes could be masking it or offsetting it. A concurrent v1 control would decide it [inferred].
  - Why mobile share jumped: not ruled out. It could be a seasonal or marketing change, or v2 itself could have pushed users toward mobile. The data don't say [guess].
- Checks run:
  - Completeness: pass. Both weeks have 7 days of data in every segment [measured].
  - Mix-shift decomposition: pass. Standardized to the prior week's mix, it gives the adjusted figure above [measured].
  - Confidence intervals: both are normal-approximation intervals on pooled counts. Daily variation is not modelled.
  - Experiment-style checks (SRM): skipped, because there was no randomized split.

## Caveats, and what would change the answer
- With no concurrent v1 traffic, any v2 effect shared across platforms is indistinguishable from other week-level changes.
- Only the week-over-week data was used. Pre-period weeks would show whether the mobile shift began before 09-28.
- The release log lists only the ranker rollout, so I can't see other launches that week.
- A v1 holdout, or a staggered rollout by country, would give a real causal estimate.

## Provenance
- Metric: CTR = clicks / searches, from search_daily [guess]. There is no metrics.json in the directory.
- Data: search_daily and release_log, through 2026-10-04. Both weeks are complete.
- Reconciled: not done (no dashboard or reference figure provided).
- Queries and checks: ad hoc Python against warehouse.db, run inline. I did not use the logging tool query.py, so there is no log file.