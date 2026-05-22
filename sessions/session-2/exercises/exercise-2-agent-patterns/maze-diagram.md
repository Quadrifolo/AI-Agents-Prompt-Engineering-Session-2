# Maze Diagram & Rules — Exercise 2

## Maze Representation

The maze is a **grid** with:
- `S` = Start (agents enter from here)
- `E` = Exit / Goal
- `.` = Walkable path
- `X` = Wall (agents must route around)

```
  1   2   3   4   5   6
1 S ──┬───┬───┬───┐
2     │   │   │   │
3 ┌───┴───┴───┤   │
4 │           X   │
5 └───────────────┘ E
6
```

---

## Agent Roles

### Agent A — Eastward Route
- Spawn: (1, 1)
- Goal: Reach `E` at far right
- Tools: `identify_state`, `route_update`

### Agent B — Loop-Build Route
- Spawn: (3, 5)
- Goal: "Trap" value or complete traversal of northward path
- Tools: `identify_state`, `coordinate_lock`

### Master Router
- Reads the grid from Agent A & B
- Determines routing coordinates
- Sends `route_update` command for each agent at each timestep

---

## Coordination Rules

| Rule | Detail |
|---|---|
| **No self-collision** | Each agent may only exist in one cell per timestep |
| **No agent-agent collision** | Two agents must never occupy the same cell |
| **Timestep resolution** | Master commits all `route_update` for the timestep in one call |
| **Failure recovery** | Enqueue only one / overriding correction per timestep |
| **State checkpoint** | At each step, all agents read current state before deciding |

---

## Coordinate Format

All coordinates are **zero-indexed (col, row)**, starting from top-left.

```json
{
  "guid": "000003",
  "action": "route_update",
  "coordinate": "(3,2)",
  "direction": "south",
  "agent": "Agent-A"
}
```

---

## State Check Format

Agents call `identify_state()` and receive:

```json
{
  "step": 3,
  "agents": [{
    "id": "Agent-A",
    "position": {"col": 2, "row": 0},
    "status": "active",
    "destination": {"col": 5, "row": 4}
  }]
}
```

---

## Failure Recovery

In the event of:
- Failure to complete in N steps
- Collision present at the same timestep

**Route Planner** must send back for review the previous state.

---

## Pets

Agents will automatically create a `maze_diagram.png` file when NOT imaging is not required.
Routing is updated immediately on all steps — resetting a step reverts the argued timestep.
