## Answer
Headline: can't tell. v2's own effect isn't identified, but within each platform CTR didn't move (about 0.0 pp).
Overall CTR fell 2.10 pp, and almost all of that is a shift in traffic mix toward mobile, which has lower CTR. Within each platform, CTR was flat.
- Observed: −2.10 pp (±0.15 pp), from 30.42% to 28.32% [measured]
- Adjusted: −0.01 pp (±0.16 pp), holding the platform mix fixed at the prior week's mix (60% desktop, 40% mobile) [measured]
- Causal effect: not identified. v2 went to 100% of traffic at once, so there was no concurrent v1 control. Identifying it would need a holdout or a staggered rollout, or an explanation for the mix shift.

## What it means for the rollback decision
The mix-adjusted interval is about −0.17 to +0.15 pp, so it rules out a v2 CTR loss larger than about 0.2 pp within a platform. The 2.1 pp drop is not evidence against v2. I'd hold off on a rollback based on CTR. The mix shift is the thing to investigate, because v2 could be causing it.

## Why we believe it
- Alternatives considered:
  - Platform mix shift: ruled in as the main driver. Mobile's share of searches went from 40.1% to 55.1%, and mobile CTR is about 22% against about 36% on desktop. Within-platform changes are −0.04 pp for desktop and +0.03 pp for mobile. [measured]
  - Did v2 itself cause the mix shift (for example by hurting desktop search volume)? Not ruled out. Desktop searches fell 25% and mobile searches rose 37%. The decisive evidence would be a v2 holdout or a check of whether a traffic or routing change happened on 09-28. [inferred]
  - Other time-coincident changes: not ruled out. release_log lists only the v2 rollout, and there is no control group. [inferred]
- Checks run:
  - Per-platform CTR comparison: pass. Both platform changes are within ±0.23 pp, with intervals that include 0.
  - Standardization to the prior week's mix: pass. The result is −0.01 pp.
  - Reconciliation with a dashboard: could not run. No dashboard was available.
  - The provided ds-mode checks and verify tools: skipped. I did not run them.

## Caveats, and what would change the answer
- This is a before/after comparison with one week on each side. Seasonality and other 09-28 changes can't be separated from v2.
- The intervals are binomial approximations on pooled counts. They ignore day-to-day correlation.
- If v2 caused the mix shift, part of the −2.1 pp is attributable to v2 indirectly. That would not show up in the adjusted figure.
- Country was not examined, and neither was query-level data.

## Provenance
- Metric: CTR = sum(clicks) / sum(searches), stated here [guess]. There is no metrics.json.
- Data: search_daily and release_log, covering 2026-09-21 to 2026-10-04.
- Reconciled: not done (no dashboard or source to compare with).
- Queries and checks: ad hoc inline Python against warehouse.db. I did not log them with query.py.