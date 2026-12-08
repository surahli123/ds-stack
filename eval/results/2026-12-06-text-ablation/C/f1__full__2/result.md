## Answer
Headline: can't tell (the data can't isolate v2's effect. Within platforms CTR didn't move, and the whole drop is a platform-mix shift.)
Overall CTR fell about 2.1 pp, but the drop comes from traffic shifting to mobile, which has a lower CTR. CTR within each platform didn't change.
- Observed: −2.10 pp (−2.25 to −1.95 pp). Overall CTR went from 30.42% to 28.32%. [measured]
- Adjusted: +0.00 pp (−0.15 to +0.15 pp), holding platform mix fixed at the week-2 mix. Desktop was −0.04 pp (−0.26 to +0.18) and mobile was +0.03 pp (−0.17 to +0.24). [measured]
- Causal effect: not identified. v2 went to 100% of traffic on 9/28 with no holdout, so ranker is fully confounded with week. A holdout or a staggered rollout would identify it.

## What it means for the rollback decision
The mix-adjusted interval (±0.15 pp) rules out a within-platform CTR loss larger than about 0.15 pp. The PM's claim of about −2 pp from v2 is not supported. I don't know your rollback threshold. If it is larger than 0.15 pp, this data gives no reason to roll back. [inferred]

## Why we believe it
- Alternatives considered:
  - Platform mix shift: ruled in. Mobile's share of searches rose from 40% to 55% (281k of 700k searches, then 386k of 700k). Mobile CTR is about 22% and desktop about 36%. The mix shift accounts for −2.10 pp of the −2.10 pp. [measured]
  - Country mix: ruled out. The US share was flat (55%), and both countries fell by a similar amount, which is consistent with the platform shift. [measured]
  - A real v2 effect hidden within platforms: not ruled out. The interval is ±0.15 pp, and the week-over-week comparison can't separate v2 from anything else that changed that week. [inferred]
  - Why mobile share rose, such as a campaign, an app release or seasonality: not ruled out. It could itself be linked to the rollout, for example if v2 changed which users search on mobile. Checking what else changed that week would decide it. [guess]
- Checks run:
  - Daily series: pass. Volumes are stable, with about 100k searches a day on both sides. The drop is a step on 9/28, not a trend. [measured]
  - release_log: pass. Its only entry is the v2 rollout on 9/28. It shows no other release, but it may be incomplete. [measured]
  - Standard `.claude/skills` check scripts: skipped. I used ad hoc Python queries, which aren't logged by `query.py`.

## Caveats, and what would change the answer
- This is a before/after comparison with no control group. Anything else that changed on 9/28 would be mixed in with v2.
- Intervals are binomial and ignore day-to-day variation. With only 7 days per week they are likely somewhat too narrow.
- Only platform and country were available to adjust for. Other mix shifts, such as query type or user cohort, could hide a v2 effect.
- A holdout of v1 traffic, or the pre-9/28 mobile share trend, would change the answer.

## Provenance
- Metric: CTR = clicks / searches, summed over the week. This is [guess] because no metrics.json was present.
- Data: `search_daily` and `release_log` in warehouse.db, 2026-09-21 to 2026-10-04 (both weeks complete).
- Reconciled: not done (no dashboard or source figure was available).
- Queries and checks: run inline with Python and sqlite3 in this session. They are not saved to a file.