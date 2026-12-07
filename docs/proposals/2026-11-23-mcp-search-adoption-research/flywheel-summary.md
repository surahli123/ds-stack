# Data flywheel for agentic search adoption: one-page summary

The full method is in [`flywheel-and-analysis.md`](flywheel-and-analysis.md).

## The proposal

We measure adoption of agentic search as meaningful usage, not call volume, and we run the analysis as a loop that repeats with every shipped change. Each turn tells the owning team which task types hold the most unmet demand and which lever is holding adoption back.

![Data flywheel for agentic search adoption](diagrams/data-flywheel.png)

The research covers steps 1 to 3. The agentic search team, the service engineers and product act in step 4.

## The numbers

| Number | Definition | Why |
|---|---|---|
| Main | Meaningful agentic requests per active person per week | Rises only when the right requests reach agentic search and finish well |
| Reach | Share of people with search activity who had at least one | Shows whether usage sits with a few people |
| Guard | Share of agentic requests that were not needed | Shows when the main number is inflated by over-calling |

"Meaningful" has three levels, reported side by side as the data for each arrives: the request completed without fallback; the calling agent did not redo it; later rounds contributed to the answer.

## What each turn produces

1. The three numbers.
2. A list of task types ranked by gap: requests that looked as if they needed agentic search, against those that got it.
3. The constraining lever:

| Lever | Sign | Who acts |
|---|---|---|
| Tool definition (description and parameter schema) | Needed requests go to light | Agentic search team |
| Reliability and speed | Requests fall back, time out or are redone | Service engineers |
| The person's awareness | Usage sits with a few people | Product |

## How we judge need without reading queries

- **Now:** proxies from existing data. A chain of searches with little overlap in results, and reads from more than one of them, looks like multi-step work done by hand.
- **Later:** the service's own trace. A request needed agentic search when a single light retrieval would have missed the cited documents and later rounds found them.
- **Task types** are defined by the shape of the calling agent's behaviour and by the source systems touched, so each can be written as a sentence in a tool definition.

The label only has to rank task types, so the first turn does not wait for it.

## What we need from other teams

| Need | From | Unlocks |
|---|---|---|
| Document identifier on read calls | MCP team | Whether a result was used; level 2 of "meaningful" |
| Join key between the MCP row and the service record | MCP team and service engineers | Tying a service record to a person |
| Shadow light retrieval on a sample | Service engineers | The cleanest evidence of need |
| Version of the tool definition on each call | MCP team | Comparing one turn with the next |

## What this will not tell us

- Proxies estimate a population. They do not label single requests.
- The count of missed requests is an extrapolation with wide limits.
- A change in the numbers between turns shows that they moved, not why.
- The share of requests that truly need agentic search is likely to be small, so early-access counts per task type will be low.
