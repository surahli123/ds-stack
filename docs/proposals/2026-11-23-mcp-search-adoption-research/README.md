# MCP search adoption research

Research on how search through an MCP server is used, to learn which types of task truly need agentic search and what holds its adoption back. The research covers the inside of the agentic search service. It does not build the service or write its tool definition.

This folder is public, so it is anonymised: internal names are placeholders and no observed numbers appear. Versions with real names and data stay in the internal environment.

## Start here

Read these two, in this order. Together they are the current state of the work.

1. [`context-and-decisions.md`](context-and-decisions.md): what is decided, what was tried and dropped, and what is still open. Its first section is a six-line anchor.
2. [`flywheel-and-analysis.md`](flywheel-and-analysis.md): the method. The loop, the numbers, the need label and its proxies, task types, and what each turn produces.

Where another file in this folder disagrees with these two, these two are right.

A person who wants the proposal on one page should read [`flywheel-summary.md`](flywheel-summary.md). An agent doing the work should read the full method.

## Every file and its status

| File | What it is | Status |
|---|---|---|
| [`context-and-decisions.md`](context-and-decisions.md) | The record of decisions and the guard against drift | Current |
| [`flywheel-and-analysis.md`](flywheel-and-analysis.md) | The analysis method | Current |
| [`flywheel-summary.md`](flywheel-summary.md) | One-page summary of the method, for engineers and managers | Current |
| [`instrumentation-requirements.md`](instrumentation-requirements.md) | What the service should record, what is assumed on the MCP side, and the join between them | Current as a template. The internal instrumentation document, adapted from it, is the working copy |
| [`mcp-data-checklist.md`](mcp-data-checklist.md) | One-page confirmation request for the MCP team | Current |
| [`research-plan.md`](research-plan.md) | The original plan: research questions, hypotheses, workstreams, timeline | Reference. Sections 4.3 to 4.5 (latent demand, adoption funnel, value) are superseded by `flywheel-and-analysis.md` |
| [`meta-prompt.md`](meta-prompt.md) | Entry prompt for the internal agent's first run | Used once. Keep for a fresh start only |
| [`internal-agent-brief.md`](internal-agent-brief.md) | Standing brief that went with the first run | Used once. Its scope still holds; the method is now in `flywheel-and-analysis.md` |
| [`service-internal-section-draft.md`](service-internal-section-draft.md) | Draft section on the inside of the service, for the internal report | Used once. The internal report is the working copy |
| [`agent-update-2026-12-03.md`](agent-update-2026-12-03.md) | First update note for the internal agent | Apply once, in date order |
| [`agent-update-2026-12-07.md`](agent-update-2026-12-07.md) | Second update note for the internal agent | Apply once, in date order |
| [`diagrams/`](diagrams) | The flywheel and the three levels of meaningful usage, each as SVG, PNG and JSON source | Current |

## For an agent picking up this work

**A session that continues earlier work.** Read the two files under "Start here", then check whether every update note has been applied to your internal decision log. Apply any that has not, oldest first.

**A fresh start with no earlier work.** Follow `meta-prompt.md`, which brings in the brief and the draft section, then apply the update notes in date order.

**In both cases.** Your internal decision log is more current than this folder. Where they differ, the log is right. Do not treat a file marked "Reference" or "Used once" as instructions.

## A block for the internal project's CLAUDE.md

Put this in the instruction file that the internal project loads at the start of every session, so that the scope does not depend on a pasted note. Replace the path in the last line.

```markdown
## Agentic search research: scope

1. The subject is the inside of the agentic search service: its sub-searches and the logic that connects them. The MCP entry side belongs to the MCP team.
2. The question is which types of task truly need agentic search. Findings are about task types, not tenants or users.
3. The owner does research. The owner does not build the service, write the tool definition or evaluate changes to it.
4. Need is judged by what later rounds contributed, never by how many steps were run.
5. The goal is meaningful usage, not call volume.
6. Do the work and report. Do not reopen what is settled, and do not redo what has already been answered.

The decision log at <internal path> records what is settled and what is open. Read it before starting, and update it when a question is answered.
```
