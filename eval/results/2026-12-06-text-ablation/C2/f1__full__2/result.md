## Answer
Headline: can't tell (the within-segment estimate is +0.00 pp, 95% interval -0.15 to +0.15, but that is not a causal estimate)
Overall CTR fell about 2.1 pp, and almost all of the fall comes from a shift of search volume toward mobile, which has a lower CTR. CTR within each platform and country segment didn't move.
- Observed: -2.10 pp (-2.25 to -1.95); CTR went from 30.42% to 28.32% [measured, q1]
- Adjusted: +0.00 pp (-0.15 to +0.15), holding platform × country mix fixed at the post-launch mix [measured]
- Causal effect: not identified. There was no concurrent control, because v2 went to 100% of traffic at once. A holdout, or a staggered or partial rollout, would identify it.

## What it means for the rollback decision
Within segments, v2 CTR is statistically indistinguishable from v1, and any v2 harm would have to be larger than about 0.15 pp to show up there. The 2.1 pp drop is not evidence against v2, so it doesn't justify a rollback on CTR grounds. It is also not proof that v2 is harmless, because this is a before/after comparison.

## Why we believe it
- Alternatives considered:
  - v2 lowered CTR within segments: ruled out at the ±0.15 pp level. Every segment is flat: desktop US 37.07→37.07, desktop other 34.79→34.71, mobile US 22.66→22.71, mobile other 21.24→21.25 [measured]
  - Mix shift to mobile: ruled in. Mobile searches rose from about 40% to about 55% of volume (my read of the segment counts, not a separate check), and mobile CTR is roughly 22% against roughly 36% on desktop [measured]
  - v2 itself caused the mix shift (for example, a worse desktop experience pushing users to mobile): not ruled out. Total searches are flat (699.6k vs 700.4k), but desktop volume fell and mobile rose. Checking the timing of the shift against the rollout, or a holdout, would decide it [guess]
  - Seasonality, a client release, or a traffic-source change driving the mix shift: not ruled out. release_log lists only the v2 rollout [inferred]
- Checks run:
  - Mix-shift decomposition (my own script, not the packaged mix_shift check): pass. The within-segment effect is about 0 and the mix effect is about -2.1 pp
  - Completeness: pass. Both weeks have 28 rows (7 days × 4 segments), and the data ends 2026-10-04
  - SRM and fanout: skipped. This isn't an experiment and there are no joins

## Caveats, and what would change the answer
- This is a two-week before/after comparison with one change point. Anything else that changed on 2026-09-28 is confounded with v2.
- The intervals use a binomial approximation and ignore day-to-day variation. Only two weeks are available.
- If the mobile shift turns out to be caused by v2, the full -2.1 pp would count as an effect of v2.

## Provenance
- Metric: CTR = clicks / searches, summed over the week. This definition is stated here [guess]; there is no metrics.json.
- Data: search_daily and release_log, through 2026-10-04
- Reconciled: not done (no dashboard or source to compare against)
- Queries and checks: q1 in .ds-queries.log. The segment query and the decomposition were run inline and are not logged.