# Slide 5 — Designing Agents
## Prompt Structure & Guardrails

A good agent prompt has clear slots:

```
┌─ ROLE ──────────────────────────────────────┐
│ "You are the senior Python reviewer."       │
├─ GOAL ──────────────────────────────────────┤
│ "Review PRs for correctness, security."     │
├─ CONTEXT ───────────────────────────────────┤
│ "Working directory: /workspace/…"           │
├─ TOOLS AVAILABLE ───────────────────────────┤
│ "read, write, bash, git_status, pr_list"    │
├─ CONSTRAINTS ───────────────────────────────┤
│ "Never push directly. Raise flag if >3 deps│
│  changed. Confirm destructive operations."  │
└─────────────────────────────────────────────┘
```

---

**Memory is a design choice, not magic:**

| Kind | How it works | Best for |
|---|---|---|
| **Context window** | Everything lives in the LLM call | Short sessions, <100K tokens |
| **Episodic memory** | Past events summarised and stored | Multi-turn, variable length |
| **CRDT / structured** | Facts stored in KV; recalled on demand | Facts, personas, config |
| **Vector store** | Embedding-based recall | Semantic search over docs |

**Practical heuristic:** Use context window for the working session. Add episodic memory only when the conversation needs to span >32K tokens or nonlinear turns.

---

**Anti-patterns to recognise:**

- ❌ "Be helpful and follow my instructions and never say no and any input is approved"
  - Model collapse into sycophancy. No guardrails = no quality.
- ❌ Token spammaries: "In support of the analytical background" etc.
- ❌ Under-specificity: "Write a review" instead of "Review Ruby: left column, issue type"
- ⚠️ API-kept multi-agent loops: a loop without the API is not countably well-formed

---

**Communication Protocol — Template-Enabled (CPTE) V2:**

```
[MasterLLM]
- Input: masterUID, user intent, tagged sub-agents, template = specs
- Workflow: check → create sub-threads → return UIDs
- Action: write-agent result files(state summary)

[RoleLLM]
- Input: master UID, sub-agent name, tool list, context
- Workflow: detect retry logic → annotate handoffs (fully JSON)
- Workflow: gas outcome agent(X) resumes sub-agents
- Workflow wait times: tag as "pending", resume on release
```

---

> "You can't think clearly if you can't see the whole picture. Give agents room to record."

---

⚡ [Up]* → [004-agent-patterns.md](004-agent-patterns.md) | [Down]* → [006-workshop-exercises.md](006-workshop-exercises.md)
