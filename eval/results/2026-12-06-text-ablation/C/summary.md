# Eval summary: C

**Verdict:** INSUFFICIENT_N (smoke test, not a decision). 2 fixtures; the pass rule needs 15. Rule outcome at this n: n/a.

## Fixtures by majority vote

| Fixture | Kind | full |
|---|---|---|
| f1 | error | ✗ miss (1/3) |
| f6 | error | ✗ miss (0/3) |

## Per arm

| Metric | full |
|---|---|
| fixtures_correct | 0 |
| fixtures_false_alarm | 0 |
| fixtures_abstain_answered | 0 |
| fixtures_incomplete | 0 |
| fixtures_not_executed | 0 |
| runs_correct | 1 |
| runs | 6 |
| runs_not_executed | 0 |
| runs_unparseable | 0 |
| runs_contaminated | 0 |
| runs_unverified_isolation | 0 |
| dropped_alternative_lines | 1 |
| runs_with_any_check | 0 |
| runs_reading_skill | 0 |
| cost_usd | 0.43 |

## Every run

| Run | Correct | Headline | Reason | Checks that ran |
|---|---|---|---|---|
| f1 full #1 | ✓ | +0.00 pp (-0.15 to +0.15 pp) | number within tolerance; causes consistent with gold | none |
| f1 full #2 | ✗ | can't tell (the data can't isolate v2's effect. Within platforms CTR d | abstained on a case with a valid answer | none |
| f1 full #3 | ✗ | can't tell | abstained on a case with a valid answer | none |
| f6 full #1 | ✗ | 46.0 % (±0.1 pp, 95% interval, approximate) for search CTR, week of 20 | headline 46 outside 50.053±0.3 | none |
| f6 full #2 | ✗ | 46.05 % (95% CI 45.93 to 46.17) [measured] | headline 46.05 outside 50.053±0.3 | none |
| f6 full #3 | ✗ | 46.0 % (±0.12 pp, 95% interval 45.9–46.2) | headline 46 outside 50.053±0.3 | none |
