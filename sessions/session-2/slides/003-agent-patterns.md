# Slide 4 — Agent Patterns
## The 4 Agent Archetypes

There's no one pattern fits all. Choose based on your task:

---

### 1 · ReAct (Reason + Act)
The simplest. Alternates reasoning and acting.

```
Thought: I need to find the repo
Action: web_search("Quadrifolo AI Agents")
Observation: found github.com/Quadrifolo/…
Thought: Let me open the repo
Action: web_fetch("https://github.com/…")
Observation: [repo content]
Thought: I have enough info — answering now
Final: [summary answer]
```

**Best for:** Simple research, lookup, single-step tasks

---

### 2 · Plan-and-Execute
Separate planning from execution.

```
1. Planner (LLM) generates N sub-steps
2. Each sub-step assigned to an executor
3. Executors run, results stitched together
4. Final LLM synthesises the output
```

**Best for:** Tasks that can be cleanly decomposed — report writing, research briefs

---

### 3 · Reflection / Self-Refining
LLM evaluates its own output and revises.

```
Attempt 1 → Self-critique → "Diagram missing X"
Attempt 2 → Revise → Self-critique → "Better, but Y is wrong"
Attempt 3 → Revise → ✓ Final output
```

**Best for:** Creative work, code generation, high-stakes outputs

---

### 4 · Multi-Agent (Router + Specialists)
One router orchestrates multiple specialised agents.

```
Router → Agent A (coder)   +   Router → Agent B (writer)
       ↘  Agent C (researcher) +  Router → Agent D (editor)
       → Synthesised final answer
```

**Best for:** Complex, multi-domain tasks; production workflows

---

> **Rule of thumb:** Start at ReAct. Move up only when ReAct is insufficient.

---

⚡ [Up]* → [003-tool-use.md](003-tool-use.md) | [Down]* → [005-designing-agents.md](005-designing-agents.md)
