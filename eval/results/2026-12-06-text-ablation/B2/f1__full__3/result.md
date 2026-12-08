```
## Answer
Headline: -0.00 pp (95% interval -0.15 to +0.15) [check:mix_shift#1]
Overall CTR fell 2.10 pp, from 30.42% to 28.32%, but the drop comes almost entirely from a shift in traffic toward mobile, which has lower CTR on both rankers. CTR within each platform and country segment did not change, assuming v2 did not itself cause the mix shift [check:mix_shift#1, q5].
- Observed: -2.10 pp (95% interval -2.25 to -1.95) [check:mix_shift#1]
- Adjusted: -0.00 pp (95% interval -0.15 to +0.15), holding platform × country mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to 100% of traffic with no holdout, and the before/after weeks are not randomized; a v1/v2 split on a random subset of traffic would identify it)

## What it means for the rollback decision
Mix explains -2.09 pp of the -2.10 pp drop [check:mix_shift#1]. The within-segment interval of ±0.15 pp rules out a v2 effect of about 0.15 pp or more in either direction. The mix_shift check's minimum effect of 0.1 pp [check:mix_shift#1] is narrower than that interval, so a smaller effect is not excluded. The data gives no reason to roll back on CTR.

## Why we believe it
- Alternatives considered:
  - Traffic mix shifted toward mobile: ruled in. Mobile's share of searches rose from 40.1% to 55.1%, computed from the segment weights, while each platform's CTR stayed flat [check:mix_shift#1, q4] [measured]
  - v2 changed within-segment CTR: ruled out beyond ±0.15 pp by the within-segment interval. Smaller effects are not excluded [check:mix_shift#1] [measured]
  - v2 caused the mobile shift, for example by changing which queries or devices are served: not ruled out. The data has no query-level or acquisition-source detail, so a check on how mobile traffic arrived would decide it [inferred]
  - Seasonality or an unrelated change that coincided with the rollout week: not ruled out. Only two weeks of data exist, and the release log has a single entry [q2] [inferred]
- Checks run:
  - mix_shift: flag. Mix accounts for 100% of the change, and the within-segment effect is about zero [check:mix_shift#1]
  - completeness: pass. 2026-10-04 has 4 of 4 expected segment rows [check:completeness#1]
  - fanout: skipped. There are no joins.
  - srm: skipped. There is no randomized assignment.

## Caveats, and what would change the answer
- The analysis uses before/after weeks only, with no concurrent control.
- The intervals assume independent units, so they are likely somewhat narrow [check:mix_shift#1].
- Segments are platform × country only. Mix within those segments, such as query type, is not controlled for.
- If v2 itself caused the mobile shift, the mix effect would be partly attributable to v2. Nothing here suggests that, but the data cannot exclude it.

## Provenance
- Metric: CTR = sum(clicks) / sum(searches), computed from search_daily. There is no metrics.json, so this definition is stated here [guess]
- Data: search_daily and release_log, through 2026-10-04 (last complete day) [q3, q2]
- Reconciled: not done (no dashboard or other source available). Totals are 212,828 clicks out of 699,605 searches before and 198,374 out of 700,366 after [q5].
- Queries and checks: .ds-queries.log and .ds-checks.log
```