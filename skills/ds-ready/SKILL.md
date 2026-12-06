---
name: ds-ready
description: >-
  Use before ds-stack runs on a new work project, and again whenever readouts
  fall back to [guess] definitions: "is this project ready for ds-stack", "set
  up ds-stack here", "audit the overlay", "what's missing for ds-mode",
  "检查这个项目能不能用 ds-stack", "帮我准备 ds-stack 的配置". Audits the
  private overlay, the data sources, the project's AGENTS.md and the tables and
  metrics past analyses used; lists the gaps; and writes questions for each
  metric owner. It never writes a metric definition. Also runs on /ds-ready.
---

# ds-ready

ds-mode can only be as right as the definitions it reads. This skill checks that a work project gives it what it needs: the team's metric definitions, notes on the tables, the runner and reviewer settings, and an AGENTS.md that loads ds-mode. It lists what is missing and writes the questions that get it filled in. People write the answers; this skill never drafts a definition.

## Steps

1. From the project folder, with the overlay in `$DS_OVERLAY_DIR`, run `python3 <skills>/ds-ready/tools/audit.py --db <warehouse.db>` (`--help` for the rest). Its report lists each gap as blocking or recommended, and writes questions for each metric owner.
2. Fix the blocking gaps first. Send each `ds-ready/questions-<owner>.md` to that owner. A person on the team writes the answers into the overlay's `metrics.json` and `tables.json`. Don't let an agent draft them: a wrong definition becomes every later answer.
3. Run the audit again until it says `ready`, then run test 1 of `docs/porting.md`.
