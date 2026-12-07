# Update note for the internal agent (2026-12-07)

Paste the text below to the internal agent. It follows the note of 2026-12-03 and assumes the agent has acted on that one. If the internal environment cannot reach GitHub, paste the two files it names below the note.

---

This is a second update to the agentic search research. Since the last note, the owner has checked the method against work published in the past two months and changed four details. Nothing in the scope or the goal has changed. Your job is to take the four changes on board and adjust the analysis you have already run, without starting it again.

Read these two files from the public repository `surahli123/ds-stack`, in this order:

1. `docs/proposals/2026-11-23-mcp-search-adoption-research/context-and-decisions.md`
   New in "Settled": "Five verdicts, not three", "No reliance on a session identifier" and "This is the harness loop". The paragraph "What each turn produces" now names the first lever as the tool definition. One new item in "Still open", on training.
2. `docs/proposals/2026-11-23-mcp-search-adoption-research/flywheel-and-analysis.md`
   Changed: the verdict table under "The label, once the service trace exists"; the paragraph on the first lever under "What each turn produces"; the definition of a chain under "Proxies from data that exists now". New: the sections "Two flywheels, and which one this is" and "What recent work says".

Both files are anonymised. Map them to internal names with the mapping you already have, and keep everything you produce internal.

**The four changes, and why.**

1. *Five verdicts.* A completed agentic request is now judged needed, not needed, not recoverable, agentic did worse, or unclear. Published comparisons of single-step and multi-step retrieval find that some questions are answered by neither path and a few get worse with the agentic one. Counting those as needed or not needed would bias both rates.
2. *The first lever is the tool definition.* It covers the description and the parameter schema. Callers here pick an effort level, which is a parameter value, and controlled tests found that schema changes moved tool choice more than description changes.
3. *Chains do not depend on a session identifier.* A chain is a run of search and read calls from the same user and client with no long gap. The current MCP specification is reported to have no protocol-level session.
4. *This is the harness loop.* The loop changes the tool definition and the service's behaviour. It does not train a model.

**Then do the following, in order.**

1. **Update your living decision log** with the three new settled points, the change to the first lever, and the new open item.

2. **Rebuild chains without the session identifier**, if your first-turn analysis used one. Use user, client and a time gap, and state the gap you chose. Report how the shape counts changed. If they barely moved, say so and keep going.

3. **Apply the five verdicts where the data supports them.** The definitions of "not recoverable" and "agentic did worse" in the method file are a first draft. Apply them as written, show the count in each verdict, and say where a definition did not fit the data. Do not redesign them; report what you saw and the owner will decide. Report every rate with its count, because the needed group is expected to be small.

4. **Record the facts about the tool definition.** State the effort parameter's name, its allowed values and its default, and whether each call records the version of the tool definition it saw. If it does not, say what would have to change and add it to the gaps in your instrumentation document. Report facts only. Proposing wording or a schema for the tool is the agentic search team's work.

5. **Check the session claim against the source.** Find which version of the MCP specification the server implements, and whether that version has protocol-level sessions. Give the evidence: the specification text and the server code. The public file states this from a secondary source, so your finding replaces it.

6. **Report briefly:** what changed in the numbers after steps 2 and 3; the facts from steps 4 and 5; and anything in the two files that your evidence contradicts.

**What not to do.** Do not start any model training, router training or reward design. The method file explains what a weights loop would need so that the option stays open; whether to pursue it is listed under "Still open" for engineering and privacy review. Do not treat the section "What recent work says" as a reading list to work through: its effects are already folded into the method.

**How to work.** As before: treat "Settled" as given, do not propose what is under "Tried and dropped", choose the reading that fits the settled points when something is unclear and say in one line which you chose, and collect questions for the end.
