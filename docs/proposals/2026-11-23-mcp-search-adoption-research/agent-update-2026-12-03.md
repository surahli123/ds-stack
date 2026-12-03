# Update note for the internal agent (2026-12-03)

Paste the text below to the internal agent. It assumes one round of discussion is finished, the agent has written the instrumentation document, and part of the data is available. If the internal environment cannot reach GitHub, paste the two files it names below the note.

---

This is an update to the agentic search research you are already working on. One round of discussion is finished, you have written the instrumentation document, and part of the data is now available. The owner has since settled how the analysis will run. Your job now is to take those decisions on board and start the first analysis with the data that exists.

Read these two files from the public repository `surahli123/ds-stack`, in this order:

1. `docs/proposals/2026-11-23-mcp-search-adoption-research/context-and-decisions.md`
   This is the updated record of what is decided. Several parts are new since you last read it: the paragraphs in "Settled" from "The loop" to "What each turn produces", four new entries in "Tried and dropped", one new drift sign, and two new items in "Still open".
2. `docs/proposals/2026-11-23-mcp-search-adoption-research/flywheel-and-analysis.md`
   This is the method: the loop, the three numbers, the three levels of "meaningful", the proxies, the task types, and what each turn produces.

Both files are anonymised because the repository is public. Map them to internal names using the placeholder mapping you already made. Keep everything you produce internal.

Then do the following, in order.

1. **Update your living decision log.** Add the new settled points, the dropped ideas and the open items. Where your log already records an answer from your own earlier work, keep your answer; your log is more current than the public file.

2. **Check your instrumentation document against the section "What this depends on" in the method file.** Do not rewrite the document. Report only the gaps: for each dependency, say whether your document covers it, whether the field exists in the data today, and on what evidence. The dependency most likely to be missing is the document identifier on calls to the document read tool, tied to the search calls of the same session.

3. **Run the first turn with the data that exists**, following the section "The first turn, before launch". For each of its four outputs, either produce it or say exactly which field is missing. Compute "meaningful" at every level the data supports, and state which level each number is. Weight by person and report automation accounts separately.

4. **Report briefly:** the gaps from step 2; the numbers from step 3, with the query or code behind each; what could not be computed and why; and anything in the two files that your evidence contradicts.

**How to work.** These decisions took a long discussion and the owner does not want to repeat it. Treat "Settled" as given and do not propose what is under "Tried and dropped". When something is unclear, choose the reading that fits the settled points, say in one line which reading you chose, and carry on. Collect your questions for the end. Stop early only if you cannot read the data at all.

Two things to keep in mind, because they are the easiest to get wrong. First, the goal is meaningful usage, so do not report call volume as adoption. Second, the need label only has to rank task types, so start with the proxies and do not wait for a validated label.
