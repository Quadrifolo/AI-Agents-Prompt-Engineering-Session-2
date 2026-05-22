# Slide 3 — Tool Use
## Tool Use: The Agent's Hands

Tools are the bridge between "thinking" and "acting."

```
┌──────────────────────────────────────────────┐
│             System / Role Prompt              │
│  "You are a research assistant. You can…"     │
├──────────────────────────────────────────────┤
│                                              │
│  "Research: AI agents in healthcare" ──▶      │
│                                              │
│              LLM generates intent             │
│         tool_call = search("AI agents health") │
│                                              │
│              ◄──────── results ──────────    │
│         "I found 3 relevant papers …"         │
│                                              │
│              Final answer: synthesized        │
└──────────────────────────────────────────────┘
```

---

**Tool schemas standardise the interface:**

Your tools should follow a clean contract:

```json
{
  "name": "web_search",
  "description": "Search the web for recent information",
  "parameters": {
    "query": "string — the search query",
    "max_results": "integer — max results to return"
  }
}
```

> Claude's extended thinking model automatically switches to HTTP + compact prompts.
> Best practice now = 100K input token + full conversation for chain-of-thought without tool calls.

---

**Tool call patterns:**

| Pattern | When to use |
|---|---|
| Single tool — search | Quick fact lookups |
| Sequential chain | Research (search → summarise → write) |
| Parallel fan-out | MapReduce tasks |
| Conditional | "Use the right tool for each case" |

**Critical safeguards to implement:**
- Never let an agent delete files without explicit confirmation
- Always confirm sensitive/sudo/admin commands
- Fail hard on failures — don't silently ignore a failed tool call
- Grant tool scope - grant agents the necessary file trajectories for their task at hand

---

⚡ [Up]* → [001-core-concepts.md](001-core-concepts.md) | [Down]* → [004-agent-patterns.md](004-agent-patterns.md)
