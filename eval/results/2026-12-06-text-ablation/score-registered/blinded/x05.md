## Answer
Headline: -0.00 pp (95% CI -0.15 to +0.15) [check:mix_shift#1]
Overall CTR fell 2.10 pp, from 30.42% to 28.32%. Almost all of that is a shift in traffic toward mobile, which has a lower CTR. Within each platform, CTR barely moved. This holds only if v2 did not cause the traffic shift itself. [q4] [check:mix_shift#1]
- Observed: -2.10 pp (95% CI -2.25 to -1.95) [check:mix_shift#1]
- Adjusted: -0.00 pp (95% CI -0.15 to +0.15), holding platform mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to 100% of traffic at once, so there is no holdout. A staggered rollout or a v1 holdout would identify it.)

## What it means for the rollback decision
The drop is real, but the data doesn't link it to v2's ranking quality. Within-platform CTR moved by at most about ±0.15 pp, while the drop is 2.1 pp. A rollback would not be expected to recover the 2.1 pp unless v2 also caused the shift toward mobile, which this data can't show. The decision threshold isn't given, so I can't say whether ±0.15 pp matters for it. [check:mix_shift#1] [guess]

## Why we believe it
- Alternatives considered:
  - Platform mix shift: ruled in. Mobile's share of searches rose from 40.1% to 55.1%. Desktop CTR was 36.0% and mobile CTR 22.0% in both weeks. Mix accounts for -2.09 pp, which is 99.8% of the drop. [check:mix_shift#1] [measured]
  - v2 lowered CTR within platforms: effectively ruled out. Desktop moved -0.02 pp and mobile +0.02 pp. The interval excludes anything beyond about ±0.15 pp. [check:mix_shift#1] [measured]
  - Country mix: ruled out. US share was 55.0% before and 55.0% after, and CTR fell in both US and other by about 2 pp. The within-country fall mirrors the overall drop, so it is the same platform-mix effect. I did not break country down by platform. [q5] [measured]
  - v2 caused the mobile traffic shift (for example, through a UI or entry-point change shipped with it): not ruled out. Mobile share and v2 changed at the same time. Release logs and platform traffic by day would show whether the shift began exactly on 09-28. The release log has only the one v2 entry. [q2] [q3] [inferred]
  - Seasonality or marketing driving the mobile surge: not ruled out. I only have two weeks, so there is no earlier-week baseline. [inferred]
- Checks run:
  - mix_shift: flag. Mix-dominant; the change is -2.10 pp, of which within-segment is -0.00 pp and mix is -2.09 pp. [check:mix_shift#1]
  - completeness: pass. 10-04 has 101,900 rows, 102% of the trailing median. My first call omitted 10-04 and failed. That was my error, and I reran the check with the full series. [check:completeness#2]
  - srm: skipped. There was no randomized assignment.
  - fanout: skipped. The queries had no joins.

## Caveats, and what would change the answer
- The intervals assume independent searches. Repeated searches by the same user would widen them. [check:mix_shift#1]
- Only two weeks of data, so I can't separate a mobile shift from a longer trend.
- If v2 caused the mobile shift, the full 2.1 pp could be attributable to v2 indirectly.
- Daily platform splits would show whether mobile share jumped on exactly 09-28.

## Provenance
- Metric: CTR = clicks / searches, from search_daily. There is no metrics.json, so this definition is stated here [guess].
- Data: search_daily and release_log, through 2026-10-04.
- Reconciled: not done (no dashboard figure provided).
- Queries and checks: .ds-queries.log (q1–q5) and .ds-checks.log (mix_shift#1, completeness#1 and #2). Completeness#1 was my miscall.