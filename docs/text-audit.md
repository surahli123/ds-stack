# Text audit and ablation (2026-12-06)

**Answer.** ds-mode's and ds-verify's skill text earns its context window: with the code fixed, it beat domain-only text and no text by more than the pre-registered 2 points, twice. Deleting "restated" prose from ds-mode hurt (the agents skipped ds-verify and reported a percent in pp), so that prune is reverted. What did move into code: the interval and `[given]` rules (now ds-verify's `contract` check), ds-verify itself (now run by `verify_readout.py --stamp`), the eval prompt's format (now a file with a drift test) and the README skills table (now a test).

## Inventory

There is no CLAUDE.md, AGENTS.md or Cursor rule. The text an agent always loads is the nine skill descriptions (3,706 bytes) plus two vendored diagram skills' descriptions (954 bytes, `.claude/skills/`, loaded only in Claude Code sessions opened in this repo, not shipped in the plugin).

| Loading | Repo-owned bytes | Vendored bytes |
|---|---|---|
| Always (skill descriptions) | 3,706 | 954 |
| On trigger (SKILL.md bodies) | 43,946 | 26,684 |
| On pointer (references, runbook, prompts) | 70,971 | 155,307 |
| Human records (proposals, results, changelog) | 491,069 | 239,692 |

Two read-only agents classified 370 claims in the 17 agent-facing files. Their evidence is in `docs/text-audit/inventory-*.json`.

| Class | Claims | What happened |
|---|---|---|
| Restates code or `--help` | 89 | Deleted in ds-ready and ds-retro (untested). Deleting them in ds-mode hurt, so that deletion was reverted |
| Already enforced by a script | 62 | Kept where the ablation tested them; see below |
| Enforceable, not yet enforced | 77 | 4 converted; the rest are listed in the inventory with effort |
| Judgment | 142 | Kept |

The inventory found six places where text and code disagreed. Three are fixed: doc-types said the appendix is outside the budget, but the lint counts it at half weight; the runbook said ds-ready uses ds-mode's tools; the README said the plugin exposes "all four skills". Three are reported, not fixed: ds-verify's SKILL.md says a missing input never passes, though a missing overlay or query log is `skipped`; it says ds-mode doesn't save the request, though ds-mode does; and the runbook forbids reading gold answers and then states them.

## What moved into code

| Rule | Now | Evidence |
|---|---|---|
| Every estimate has an interval or `(no interval: …)` | ds-verify `contract` check | 0 new failures on the 89 right full-arm runs since October; fails 18 of 96 runs made without the skill |
| A `[given]` number is stated in the request | ds-verify `contract` check | Unit tests |
| ds-mode's step 8: run ds-verify | `verify_readout.py --stamp` runs it when it sits next to ds-mode, refuses to stamp without `request.md`, and refuses on a failure | The ablation's f6 failure, replayed in `tests/test_traceability.py` |
| The prompt's readout format matches the skill | `eval/arm_notes/readout_format.md` plus a test | Needed so an ablation can't change the prompt |
| README lists every skill | `tests/test_packaging.py` | The drift the inventory found |

A causal-wording check was tried and dropped. It failed legitimate sentences such as "because of duplicated category rows", "cannot say v3 caused it" and "残缺日造成的假象", so that rule stays as prose.

## Ablation

Pre-registered in `eval/ablation/preregistration.json` (commit `eab001a`) before any run:

- **Conditions.** All three share the same code and prompt (one prompt hash, no code diff); only `.md` files differ.
  - A: the full text.
  - B: domain-only, which drops ds-mode's Method and References sections, the reference files and ds-verify's SKILL.md.
  - C: one root line naming the tools.
- **Tasks.** f1 (a mix-shift question; the right answer is the Adjusted estimate) and f6 (the team's metric definition). Plain prompting missed both every time in October.
- **Score per run, 0 to 10:**
  - 5 for gold, graded by `eval/grade.py`;
  - 2 for a ds-verify pass from the probe, 1 for unverified;
  - 3 blinded binary items, judged by Opus on scrubbed readouts in shuffled order. The agent was Sonnet.
- **Prune rule.** Keep the larger text set only if its median beats the next smaller set's by at least 2 points.

| Condition | Text bytes | Gold | Probe pass | Judge items | Median | Cost per 6 runs | Median turns |
|---|---|---|---|---|---|---|---|
| A, registered (text after my prune) | 19,102 | 3/6 | 3 | 11/18 | 5.5 | $0.91 | 11.5 |
| B, registered | 5,092 | 4/6 | 0 | 12/18 | 5.5 | $0.67 | 10 |
| C, registered | 222 | 1/6 | 0 | 12/18 | 2.0 | $0.43 | 5 |
| A0, diagnostic (original text) | 27,725 | 6/6 | 3 | 14/18 | 9.0 | $0.98 | 12 |
| A2, follow-up (original text, new code) | 27,709 | 6/6 | 4 | 14/18 | 9.0 | $0.94 | 11 |
| B2, follow-up | domain-only of A2 | 5/6 | 0 | 10/18 | 6.5 | $0.80 | 10 |
| C2, follow-up | 222 | 0/6 | 0 | 11/18 | 2.0 | $0.43 | 5 |

**Deviation from the registration.** The registered A was my pruned text, not the original, and the rule then picked B. The diagnostic A0 showed the prune itself failed the rule. The follow-up (A2, B2, C2), built the same way but not pre-registered, kept the full text. The decision rests on those two comparisons of the original text.

**Leaks.** One run leaked. In B2, f6 run 3, the agent ran a filesystem search that listed a sibling checkout's eval tree. `score.py` had audited only file reads, so `grade.py` caught it, not the audit. The run was replaced, as the registration says; `score.py` now also counts grade.py's isolation verdict. All other 41 runs are isolated.

**Never opened.** Across these 18 full-text runs and the 128 full-arm transcripts since October, agents never opened `ds-mode/references/mistake-classes.md` or ds-verify's SKILL.md, and opened `review-checklist.md` in 6 of 18 runs (95 of 128 before). ds-verify's SKILL.md serves people who call `/ds-verify`, so a ds-mode agent not opening it is expected. mistake-classes.md is ds-retro's archive, reached from ds-mode only by a pointer line. The ablation tests text sets, not single files, so neither file was deleted on this evidence.

**Where text helped, and where cutting it hurt:**

- No text (C, C2): the agents abstained on f1 in 5 of 6 runs, although f1 has a valid answer, and used the obvious CTR formula on f6 in all 6, ignoring the team's definition. They cost half as much and took 5 turns instead of 11.
- Domain-only (B, B2): f1 was right every time. f6 was right in 3 of 6, missing when the agent never reached metrics.json. No B run passed the ds-verify probe, because the text that says to run it is in Method.
- Pruned full text (A): f6 was wrong 3 of 3, with the right number written as pp, and ds-verify not run. The original text got f6 right 6 of 6. The stamp change now makes that failure impossible to send.

## Deleted

Nothing in ds-mode or ds-verify: no text set failed the rule except my own prune, which is reverted. In ds-ready and ds-retro, prose restating what `audit.py` and `retro.py` print is deleted. No eval covers those skills, so that deletion is untested.

## Not done

- **The vendored diagram skills** are about 420 KB of text that no repo text references. Keeping them is the owner's call.
- **The other skills aren't ablated.** ds-plan, ds-doc, doc-tighten, cold-read and ds-interrogate have evals in `eval/plan` and `eval/writing` that could host the same design.
- **The judge is from the agent's model family.** No other family was available here.
- **Three runs per cell** separate 9 from 2 but not 9 from 8.
