# Data flywheel and analysis method (2026-12-03)

## Summary

The goal is meaningful usage of agentic search, not call volume. We run the analysis as a loop that repeats with every change to the tool or the service. Each turn produces the same three things: one main number, a list of task types ranked by unmet demand, and a statement of which lever is holding adoption back.

The hardest input is a label that says whether a request needed agentic search. We do not wait for it. Proxies from data that exists now are good enough to rank task types, and the label from the service's internal trace replaces them later.

This document adds to sections 4.3 to 4.5 of [`research-plan.md`](research-plan.md). Where the two differ, this one is newer. It uses the scope in [`context-and-decisions.md`](context-and-decisions.md): the research covers steps 1 to 3 of the loop, and other teams act in step 4.

## The loop

![Data flywheel for agentic search adoption](diagrams/data-flywheel.png)

| Step | What happens | Who |
|---|---|---|
| 1. Data | Calls leave records on the entry side (search and read calls) and inside the service (rounds, sub-searches, cited documents, fallback) | MCP team and service engineers record; the research reads |
| 2. Measure | Each agentic request gets a label or proxy for "was agentic needed?". The main number and the guard are computed from it | Research |
| 3. Diagnose | Task types are ranked by gap, and the constraining lever is named | Research |
| 4. Act | The owner of that lever changes something. One change ships at a time, and its date is recorded | Agentic search team, service engineers or product |
| Next turn | Callers' agents call the tool under the new conditions, and the same numbers are computed again | |

One turn is one shipped change. Only one description version can be served at a time during early access, so each turn is a before-and-after comparison, not a parallel test. We leave enough time between changes to read the numbers.

## The numbers

**Main number: meaningful agentic requests per active person per week.** It rises only when the right requests reach agentic search and finish well.

**Reach:** the share of people with any search activity who had at least one meaningful agentic request in the week.

**Guard:** the share of agentic requests that were not needed. A description that says "always use agentic" raises call volume and the guard together, so the guard shows when the main number is being inflated.

All three are weighted by person. Automation accounts are reported separately.

## What "meaningful" means

There are three levels. Each adds a condition and needs more data than the one before.

```mermaid
flowchart LR
    A["All agentic requests"] --> B["Level 1: completed, no fallback"]
    B --> C["Level 2: not redone by the calling agent"]
    C --> D["Level 3: later rounds contributed"]
```

| Level | Condition added | Data it needs | Available |
|---|---|---|---|
| 1 | The request completed and did not fall back to light | Status and fallback | Now. It is an upper bound and overstates meaningful usage |
| 2 | The calling agent did not redo the request | Document identifiers on search calls and on read calls | When the session trace carries them |
| 3 | Later rounds contributed to the answer | The service's step trace and a shadow light retrieval | After service-side logging |

We report all three side by side. The gaps carry information: a large gap between levels 1 and 2 means agentic results are often not enough, and a large gap between levels 2 and 3 means many requests would have been served by light search.

**Redo, not follow-up.** A calling agent normally keeps searching after an agentic result, so "no search afterwards" is not a usable sign of success. What matters is the kind of search that follows:

| Signal | Redo (the result was not enough) | Moving on (normal) |
|---|---|---|
| Overlap between the documents the next search returns and the documents agentic cited | High | Low |
| Similarity of the next query to the original (a scalar, no text) | High | Low |
| The next call | Another search, with no read in between | A read of a cited document, or a non-search tool |

A read of a cited document is the strongest positive sign that a result was used. The calling agent reads documents through a read tool on the MCP server, so this is observable once the read call records the document identifier (item M15 in [`mcp-data-checklist.md`](mcp-data-checklist.md)).

A comparison that does not depend on judging single requests: for the same caller, compare the redo rate after agentic calls with the redo rate after light calls. A caller's habit of searching repeatedly affects both sides equally.

## The label and its proxies

### The label, once the service trace exists

For each agentic request that completed, compute three values:

- **L:** the share of cited documents that first appeared in round 2 or later.
- **D:** the overlap between the documents retrieved by different sub-queries.
- **S:** the share of cited documents that a shadow light retrieval on the original query also found.

| Verdict | Condition |
|---|---|
| Not needed | S is high: one light retrieval found almost all the cited documents |
| Needed | S is low and L is high: the missing documents came from later rounds |
| Unclear | Everything else, including requests with no cited documents or no shadow retrieval |

D does not decide the verdict. It splits the needed requests into two kinds: low overlap means the question was decomposed, and high overlap means it was reworded and searched again. Thresholds are set after we see the distributions. The size of the "unclear" group is reported every turn.

L overstates need, because a service that ran later rounds tends to cite what they found even when round 1 was enough. S is the cleanest of the three, and it depends on engineering agreeing to run a shadow light retrieval on a sample.

### Proxies from data that exists now

When only light search exists, a task that needs several steps shows up as a chain of search calls made by the calling agent. Chains have three sources: retries after a weak retrieval, the calling agent's habits, and real multi-step need. Each proxy separates one of them.

| Proxy | What it separates | Needs |
|---|---|---|
| Overlap of returned documents between consecutive searches | Low overlap: different questions (multi-step need). High overlap: rewording after a weak result (retry) | Returned document identifiers |
| Documents read from more than one search in the chain | The agent combined sources, which is what agentic search does internally | Document identifier on read calls |
| Zero or few results before the next search | Marks retry chains so that they can be removed | Result count |
| Chain length against the same caller's own baseline | Removes the calling agent's habit | User and client, which exist |

From the agentic tool's early access we also use: the redo rate described above; for people who have both tools, whether their low-overlap chains are replaced by single agentic calls; and requested effort, which is weak because it follows the wording of the description. We do not use latency or response size, which have the same flaw as step counts.

### What the label has to be good enough for

It has to rank task types by unmet demand. It does not have to judge every request correctly. So the proxies are enough to start, and validation is not a gate before the first turn. When the trace exists, we check once whether the proxies ranked task types in the same order as the trace-based label, and we keep the proxies that did.

## Task types without query text

We cannot read queries, so a task type is defined by what the calling agent did and which sources it touched.

**Shape:**

| Type | Shape | Meaning for agentic |
|---|---|---|
| Single lookup | One search, zero or one read, then stop | Not needed |
| Retry | Several searches with high overlap, or an empty result in between | Not needed; this is a retrieval quality problem |
| Multi-source synthesis | Several searches with low overlap, and reads from more than one of them | Most needed |
| Broad exploration | Several searches with low overlap, and few reads | Unclear |

**Source:** which source systems the documents came from (for example a wiki and a document suite), and whether the task touched one or several. Finer document metadata is not assumed to be available.

Each type can be written as a sentence in a tool description, for example "use agentic search when the answer needs documents from more than one source". That is the form the agentic search team can act on. The same shapes exist inside the agentic service as sub-searches, so a task done by hand through light search can be compared with the same shape done by agentic search.

Shape is the calling agent's behaviour, not the task itself, and two agents can take different paths through the same task. So shapes are normalised against each caller's baseline, and the four types are a working hypothesis until they are checked against tasks of known type.

## What each turn produces

**1. The three numbers**, at each available level of "meaningful".

**2. The opportunity list.** One row per task type: requests that look as if they needed agentic search, how many got it, and the gap. Sorted by gap. Two readings come out of it:

- under-routed: needed, and went to light. This is where adoption can grow;
- over-routed: went to agentic, and not needed. This costs latency and money.

**3. The constraining lever.**

| Lever | Sign that it is the constraint | Who acts |
|---|---|---|
| Tool description | Needed requests go to light | Agentic search team |
| Reliability and speed | Requests reach agentic, then fall back, time out or are redone | Service engineers |
| The person's awareness | Usage sits with a few people; most people's agents never try agentic | Product |

**Adoption does not compound by itself here.** In most products a good experience brings the person back. Here the calling agent decides, and it does not remember last week. Repeat usage comes from the description continuing to match, or from the person learning to ask. Each gain has to be won through one of the three levers.

## The first turn, before launch

From early-access data and current light search data:

1. Level 1 of the main number, with reach, stated as an upper bound.
2. Fallback and failure rates for agentic requests.
3. Shape types on light search chains, with the proxies whose data exists.
4. A first opportunity list, even if it has only three or four task types.

Under-routing needs the MCP data scientist's entry-side data, because a request that never reached the service is not in its logs. Early-access users are employees, and their numbers are not extrapolated to customers.

## What this depends on

| Dependency | Why | Owner |
|---|---|---|
| Document identifier on read calls (M15) | Level 2, the redo signal, the multi-source proxy, and whether a snippet was enough | MCP team |
| Returned document identifiers on search calls (M12) | Overlap between searches | MCP team |
| Join key shared between the MCP row and the service | Tying a service record to a person | MCP team and service engineers |
| Shadow light retrieval on a sample | S, the cleanest evidence of need | Service engineers weigh the cost |
| Source system of a document | The source dimension of task types | To be confirmed |

## Limits

- **Proxies estimate a population.** They do not label single requests reliably.
- **Estimating missed requests is an extrapolation.** A model of need learned from requests that the agent chose to send to agentic is applied to requests it sent to light, and the two groups differ. A shadow agentic run on a sample of light requests would fix this, at a cost that engineering would have to accept. Without it, the under-routed figure is an estimate with wide limits.
- **Before-and-after comparisons are not causal.** Other things change between turns. Measuring the effect of a description change is the agentic search team's work; this loop reports whether the numbers moved.
- **The third lever is outside the research scope as currently agreed.** We measure it so that it is visible if it turns out to be the constraint. Whether the research should go further is for the owner to confirm with their manager.

## Open questions

1. Will engineering run a shadow light retrieval, and on what sample?
2. Does the read call record the document identifier today, and can it be tied to the search calls in the same session?
3. Is the source system of a document available from its identifier without reading its content?
4. Which known-type tasks can early-access users run to check the shape types and, later, the label?
