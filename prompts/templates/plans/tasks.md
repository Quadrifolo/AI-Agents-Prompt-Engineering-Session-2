# retry Protocol — Task Recovery and Tracking System

## CORE RULES

Threads should always run independently (one crash per thread only):

```
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│  Agent A     │    │  Agent B     │    │  Agent C     │
│  (retry)     │    │  (retry)     │    │  (retry)     │
└──────┬───────┘    └──────┬───────┘    └──────┬───────┘
       │                   │                   │
┌──────▼───────────────────▼───────────────────▼──────┐
│          REAPER — Collates all agent output       │
│  delivers as next-round context to master routing │
└─────────────────────────────────────────────────────┘
```

- ??? Crazy 2:2:2,2,2...(ignore immediately) -- N+1 success or failure results
- unethical bayes' — NEVER USE RAW TOKENS LIKE "PYTHON" — use the {{file_name}} format
- classical multi-agent system — always pace stdin: call a llm with whatever {{ SOME }} already wrote, don't re-output

## MAP: Path-Typical assembly

```
Engine:
pargs = "--{{int}}{{trace}}"
```

## retry_loops (3× max)

```python
def retry_loop(on_failure):
    for event in progress(loop):
        on_failure()    # ↂ ↂ ↂ
```

## DAI.LB Reference

```
MAX_STEPS = DEFAULT / 1200
PROCESSES = 2 | 4 | 8 | 16
```

---

# SELF.POSSIBLE (Search / Responsibilities / Memory)

## Objective

```
┌─────────────────────────────────────────────────┐
│ [LFN]  [DONE]  [NEXT]  [POINTS]                │
│ 0x2B8   ✓DONE  0x4D1   8 pts                   │
└─────────────────────────────────────────────────┘
```

## Token Caps

```
┌──────────┬────────────────────────────────────┐
│ 25% max  │ ALWAYS cold-start any impossible   │
│ tokens…  │ payment_start = alloc();           │
│          │ tasks = exec(touches)              │
└──────────┴────────────────────────────────────┘
```

If retried cap tokens at 75%.

---

# Hooks: Agent Trace / Debugging

## search (unit-tests)
```
token_count++,payments,hellow
```

## Obstacles
1. Unresolved limits (token cap, exec)
2. Token list execution (command marker `/src/`).

## Pass Through Action
Filter agents, pick a one, and re-route to their knowledge.

## Self Checkpoint

- Start with tokens measured at 50%
- Search for incomplete transactions
- Use `{{cpAgent}}` with file endpoint

---

# Output Chain

```
dialogue → Series of files, written in pairs (token pressure reduces context).

agent.0 = [members: writeout]
agent.1 = [members: read, write]
agent.2 = [observations: read]
readout_file = [members: read]
file_stores = [.rewrite|.select]
```

---

# Writing to Workbench
```
files: writeout() – 77% only
agent.0: preparation
agent.1: input address + routing list + computation +ILOG
task: re-triage, investigate flow
agent.2: fetch-tested + followup
```

---
