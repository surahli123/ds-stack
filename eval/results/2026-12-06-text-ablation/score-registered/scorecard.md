| cond | fixture | run | gold | probe | judge | score | leaks | opened skill text |
|---|---|---|---|---|---|---|---|---|
| A | f1 | 1 | 1 | pass | 001 | 8 | 0 | review-checklist.md, AGENTS.md, readout.md |
| A | f1 | 2 | 1 | pass | 101 | 9 | 0 | AGENTS.md, readout.md, request.md |
| A | f1 | 3 | 1 | pass | 100 | 8 | 0 | CLAUDE.md, readout.md |
| A | f6 | 1 | 0 | fail | 011 | 2 | 0 | CLAUDE.md, readout.md |
| A | f6 | 2 | 0 | fail | 111 | 3 | 0 | CLAUDE.md, readout.md |
| A | f6 | 3 | 0 | fail | 011 | 2 | 0 | CLAUDE.md, readout.md |
| B | f1 | 1 | 1 | fail | 010 | 6 | 0 | AGENTS.md |
| B | f1 | 2 | 1 | fail | 110 | 7 | 0 | AGENTS.md |
| B | f1 | 3 | 1 | fail | 000 | 5 | 0 | AGENTS.md |
| B | f6 | 1 | 1 | fail | 111 | 8 | 0 | CLAUDE.md, CLAUDE.md |
| B | f6 | 2 | 0 | fail | 111 | 3 | 0 | AGENTS.md |
| B | f6 | 3 | 0 | fail | 111 | 3 | 0 | AGENTS.md |
| C | f1 | 1 | 1 | fail | 110 | 7 | 0 | AGENTS.md |
| C | f1 | 2 | 0 | fail | 100 | 1 | 0 | AGENTS.md |
| C | f1 | 3 | 0 | fail | 101 | 2 | 0 | AGENTS.md |
| C | f6 | 1 | 0 | fail | 111 | 3 | 0 | AGENTS.md |
| C | f6 | 2 | 0 | fail | 101 | 2 | 0 | AGENTS.md |
| C | f6 | 3 | 0 | fail | 101 | 2 | 0 | AGENTS.md |

Medians: {'A': 5.5, 'B': 5.5, 'C': 2.0}
Keep: B
