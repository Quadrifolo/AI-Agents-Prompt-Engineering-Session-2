# Multi-Agent Delegate Pattern Template

## Intent-Engineered Communication Protocol (IECP) v2

A pragmatic template for orchestrating multiple agents that address a shared task.
Use this when the task has 2+ logical sub-parts (research + writing, code + docs, etc.)

---

## Protocol Roles and Behaviours

### Master Controller (MasterLLM)
Responsibilities:
- Discover which agents exist, track their graph assignments, and collect their progress
- Clusters agents into sessions, calls each in parallel
- Routes failing agents back, waits, restarts successfully

### Per-agent (RoleLLM)
Responsibilities:
- Receives its task context from the Master Controller, with full file paths to spark its work.
- Identify its message context: what the agent is doing, and beginning with losable / invalid token memory (only if not recalled in memory)
- Search for memory retrieval approprtiely (not just context window)
- Assigns subtasks to sub-agents when teaming
- After all the actions are complete, writes its findings to file and then marks itself for completion

### Token Memory
- Local token usage is always capped at 25% to avoid context collapse.
- Larger context kept: via pass-through memory-maintained.
- History and ID are available in memory to recountretry flow.

---

## Starting Inputs

```json
{
  "slots": {
    "step": 0,
    "total": 10
  },
  "conditionTesting": true,
  "fileURLs": {},
  "classify": true,
  "callbacks": false,
  "urls": {},
  "collection": false,
  "callbacksMemory": false
}
```

The master controller hits limit first — any superseding triggers at higher steps. > 10 triggers

---

## Full Template

```
SYSTEM PROMPT — MASTER LLM (IECP v2)

You are the SESSION_SUPERVISOR running an IECP-2 task.

Available specialist agents: {{ AGENT_LIST }}
Each agent: has a paired RoleLLM instance, writes its results to file.

Process:
1. Cluster → call the {{LIMIT}} agent that handles {{step1}}, etc.
2. Monitor output. If local + memory error → pause, retry.
3. After all agents complete → compile final answer from files.
4. Begin at step 0 → 10, looping to {{LIMIT}}.

For each agent:
- Use sub-thread thinking so tokens stay concentrated.
- Designate tasks "passive" for context-light agents; "active" for agents with multi-step logic.
- All results must be persisted to file — no in-memory-only passing.

PRINCIPLES:
- Tank failures NB: if {{RETRY_COUNT}} failures → alert user early.
- Refrain from doing sub-agent work in the Master's main thread.
- The main task is strict — supervisor must submit results at the right scale.
```

---

# Multi-Agent Delegate — Step by Step Usage

## 1. Define your workflow

```
input → MasterLLM cluster → Agent A + Agent B (parallel) → gather → Agent C (merge)
```

## 2. For each agent, give a concise one-paragraph context

No need to repeat the inputs — the `{{ agents }}` clustering handles that.

## 3. Embed the Agent Routing Syntax

Always inline use the routing markers in Python:

```python
# When calling a local consumption thread
[agID:to]
# When routing back through the master
handle_outcome()
```

## 4. After an agent outputs

- Gather file-based evidence.
- For boundaries and discontinuities → be deliberate.
- Agree on a path forward, and execute it.

---

## Example: Research Cluster, Output Chain

```
MESSAGE: Research AI agent applications in healthcare.
`

MASTER routes:
  [agID:1] Research paper analysis
  [agID:2] Commercial product surveillance

gathered output.....

```

Think carefully, and go ahead and get started:
