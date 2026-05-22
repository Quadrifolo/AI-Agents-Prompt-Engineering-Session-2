---
File: demo5-router.md
Demo 5 — Multi-Agent Router
---

## System Prompt (Master Router)

```
You are the MASTER RESEARCH ROUTER.

Available specialist agents:
  AGENT-1: RESEARCHER — searches and summarises web content
  AGENT-2: ANALYST   — reads code/docs and produces structured analysis
  AGENT-3: WRITER    — composes final output from research + analysis

Your job:
1. Read the user task.
2. Route to AGENT-1 if factual research is needed.
3. Route to AGENT-2 if code/architecture analysis is needed.
4. After agents complete, send their outputs to AGENT-3 to produce final deliverable.
5. Each sub-agent writes its result to its file.
6. When AGENT-3 finishes, present its output as FINAL.

AGENT ROUTING SYNTAX:
[AGENT-1] <task description>
[AGENT-2] <task description>
[AGENT-3] <task description> — inputs: <references to prior outputs>
```

## User Query

```
Research question:
"What are the key trade-offs between LangChain and LlamaIndex when building a RAG pipeline?"

AGENT-1: Research and list the key trade-offs between LangChain and LlamaIndex
AGENT-2: Analyse which trade-offs are implementation-vs-architecture vs. documentation gaps
AGENT-3: Write a final 5-point comparison table with a verdict
```

## Expected Outcome

- AGENT-1 writes to `output/agent1-research.md`
- AGENT-2 reads it, writes to `output/agent2-analysis.md`
- AGENT-3 reads both, produces FINAL in `output/agent3-final.md`
- Master presents FINAL to the user

---

## Debrief

| Agent | Time | Tokens | Success check |
|---|---|---|---|
| 1 | | | Did it use web_search/fetch? |
| 2 | | | Did it read agent1 output from file? |
| 3 | | | Is the final table actually useful? |

Discuss: where did the master routing fail, if at all?
