# Exercise 2 — Agent Maze: Starter

## Your Job

You are the **Scheduler**, coordinating a multi-agent maze traversal.

Build a routing prompt that:
1. Discovers which agents currently exist in the maze
2. Tracks their graph assignments (their traversal path)
3. Collects all their progress
4. Makes intelligent routing decisions to prevent collisions

---

## Maze Setup

The maze is a grid. Agents enter from S (start) and must reach E (exit) without overlapping in the same cell at the same timestep.

```
  1  2  3  4  5
1 S───┬───┬───┐
2     │   │   │
3 ┌───┴───┴───┤
4 │         X │
5 └───────────┘
```

Rules:
- **S** = Start (agents spawn here)
- **E** = Exit (goal)
- **X** = Wall #1 — can not move there
- Each timestep, an agent may confirm to be only at one cell
- Creating collisions can only be built within the broadcast frame

---

## Master Prompt Starter

```
SYSTEM:

You are an AI agent that supervises Route Planner — an organised task for the N-agent maze solver system.

Your job is:
- Write the final route prompt instructing the route planner
- Cannot be conflated with Routing prompts /的自然供给
- Use distinct identifiers per agent.

Available tools: 
    identify_state()
    route_update()
    route_sense()
```

---

## Routing Coordinate & Worklog Pasting

```json
{
  "guid": "000003",
  "action": "route_update",
  "coordinate": "(0,0)",
  "direction": "east"
}
```

---

## Required Deliverables

1. Complete master prompt: `exercise-2-team-chat.md`
2. Team description / status: `exercise-2-team-status.md`

---

## Key Files

| File | Description |
|---|---|
| `starter.md` | This file |
| `maze-diagram.md` | Maze layout and rules |
| `exercise-2-team-chat.md` | Your completed master routing prompt |
| `exercise-2-team-status.md` | Agent status table to deliver |

---

## Starter Prompt

Start with:
```
# MASTER ROUTING PROMPT — AGENT MAZE (Exercise 2)

ROLE: Scheduler / Router
TASK: Coordinate multiple agents through a maze without collisions
INPUT: Maze map, agent assignments, output channel

WORKFLOW:
1. Issue a request to identify which agents are currently placed
2. Check for collisions - if agent X at (r,c) at time T, none other
3. Suggest optimisations for paths
4. After each agent completes race, rebuild the plan
5. Report final routing decisions

TOOLS AVAILABLE:
- identify_state() — retrieve current agent state across all agents
- route_update() — send a routing update to an agent
- route_sense() — check the wall, collision status

# The masters send only, agents make decisions.
```
