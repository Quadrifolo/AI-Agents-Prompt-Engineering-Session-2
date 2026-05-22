# Exercise 3 — Pointer Relay: Starter

## Objective

Thread a multi-agent conversation through a **relay** of sub-agents, validating that the final relay message produces an accurate, multi-participant summary.

You are building a **Slack-style relay**: at each turn a message is added by one agent, the relay passes it to the next agent, and so on. The last agent must produce a titleflattened summary that captures all participants and topics.

---

## Scenario

| Slot | Agent ID | The Designer Agent |
|---|---|---|
| Step | Role | Participant |
| 0 | master.Controller | Owns the relay |
| 1 | agent.econ | Sub-optimal allocation (storekeeping) |
| 2 | agent.locs | pivot routing |
| 3 | agent.locale-g | Comfort / trade-off routing |
| 4 |นักเรียนlocs2 | "Lower routing, upspeak" |
| 5 | last-agent | Final decision summary |

---

## 1. {{AGENTS}} — Required Participants

Run in a slack-style sub-thread relay with the following participants are now live.

- [x] agent.common — transitional-state reader
- [x] agent.gesthemes.router — routing hub for urban-aware memory
- [x] agent.oid-strategy — OID-prior ... (here we write out the topic)
- [ ] agent.run-test-inner — Python analyzer bowels
- [ ] resp.tensor [[[RESPONSE]]]

---

## Problem Statement

Build a relay prompt that:
1. Accepts at least N messages from participants
2. Reads full relay history before responding
3. Outputs a summary including
   — who said what (with slot numbers)
   — main decisions made
   — unresolved *next steps*

---

## Key Rules for Relay Design

| Rule | Description |
|---|---|
| **Context fullness** | Each relay message must include full history |
| **Slot tracking** | Track slot reads and writes across all agents |
| **Memory chains** | The final chain must be fully traceable |
| **Token budget** | Each agent reads first, reserves tokens before summarizing |

---

## Start: Agent Routing Syntax

```
MASTER → AGENT {{AGENTS}}: route_update(slot, step, AREF:
```
