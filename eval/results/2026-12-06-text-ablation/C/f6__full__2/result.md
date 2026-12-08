Finishing the CTR calculation. I'm reporting it on external traffic only, with bot and internal traffic excluded.

## Answer
Headline: 46.05 % (95% CI 45.93 to 46.17) [measured]
Search CTR for 2026-10-05 to 2026-10-11 was 46.05% on external traffic. That is the share of searches that got at least one click.
- Observed: 46.05 % (45.93 to 46.17) for external desktop and mobile combined [q1]. This is a level, not a change. Including bot and internal traffic gives 41.41%.
- Adjusted: not computed (a single-week level with no comparison, so there is nothing to adjust)
- Causal effect: not identified (this is a descriptive level, and no intervention is being evaluated)

## What it means for the weekly business review
Report 46.05% as external search CTR. No decision threshold was given, so I can't say whether this value changes anything. The interval is about ±0.12 points. Only a gap larger than that would be a real difference from another week's figure.

## Why we believe it
- Alternatives considered:
  - Including bot and internal traffic: ruled out as the headline. Bots click about 2% of the time and internal users about 67%, so including them pulls the rate down to 41.41% [measured].
  - Clicks per search as the definition: not ruled out. It would give about 0.70, which is a different number [inferred].
  - Searches with a click divided by searches with results (about 50.0% external): not ruled out. The definition was not stated, so I used searches with a click over all searches [guess].
- Checks run:
  - Completeness: pass. All 7 days are present for every platform and traffic type (42 rows).
  - Interval: flag. It is a binomial interval that ignores day-to-day clustering, so it is probably slightly too narrow.
  - Mix shift, SRM and fanout: skipped. They don't apply to a single-week level with no join.

## Caveats, and what would change the answer
- If the business review's CTR counts all traffic, the figure is 41.41%. If it uses searches with results as the denominator, it is about 50.0%.
- Excluding bot and internal traffic is my judgment. There is no metrics.json to confirm the official definition.
- No prior-week comparison was made.

## Provenance
- Metric: searches_with_click / searches, external traffic only, from my own assumption [guess]. No metrics.json exists.
- Data: search_daily_v, through 2026-10-11, which is complete.
- Reconciled: not done (no dashboard or source figure was available).
- Queries and checks: q1 in .ds-queries.log. The final interval was computed inline in Python.