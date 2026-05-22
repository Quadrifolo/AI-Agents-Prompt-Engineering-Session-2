# Workshop Exercises — Session 2

Three progressive exercises. Move fast, iterate faster.

| # | Exercise | Time | Difficulty |
|---|---|---|---|
| 1 | Agent Craft: Prompt an agent from scratch | 40 min | Beginner |
| 2 | Agent Maze: Coordinate N agents without collisions | 60 min | Intermediate |
| 3 | Pointer Relay: Memory chain through multi-turn turns | 45 min | Advanced |

---

## Set-Up

```bash
# Choose your LLM
export LLM_PROVIDER=openai        # or anthropic, huggingface
export LLM_MODEL=gpt-4o           # or claude-3-5-sonnet-20241022
export LLM_API_KEY="your-key"

# Install runtime
pip install openai                # or anthropic, requests
```

---

## Exercise 1 — Agent Craft

### Objective
Turn a generic request into a functioning agent prompt with tool description, constraints, and output format.

### Problem Statement

> "You're a Python script with extra steps."

Your goal is to design a structured protocol for agents that **monitors Python scripts**, and **outputs a summary report with benchmarks, potential optimizations, and a confidence rating for each.**

Force the agent to respect the following:
- No sourcing, reading files without formatting and reaccess
- Must validate its inputs
- Provide confidence scores (1-10) for every benchmark

### Deliverable

- A complete system prompt file: `exercise-1-result.md`
- A tool list file: `exercise-1-tools.json`
- Evidence: run against the template prompt in `exercise-1-crafting-prompts/starter.md`

### Starter

- `sessions/session-2/exercises/exercise-1-crafting-prompts/starter.md`
- `sessions/session-2/exercises/exercise-1-crafting-prompts/tools.md`

---

## Exercise 2 — Agent Maze (Multi-Agent)

### Objective
Build a routing prompt that correctly sends tasks to N agents through a maze without collision.

### Problem Statement

> Build a routing prompt that allows agents to act in coordination. The master LLM must:
>
> - Discover which agents currently exist (in the maze)
> - Track their graph assignments (path configuration)
> - Collect all their progress
> - Make intelligent route decisions to prevent collisions

### Deliverable

- Primary file: `exercise-2-team-chat.md` (master routing prompt)
- Team description: `exercise-2-team-status.md`

### Starter

- `sessions/session-2/exercises/exercise-2-agent-patterns/starter.md`
- `sessions/session-2/exercises/exercise-2-agent-patterns/maze-diagram.md`

---

## Exercise 3 — Pointer Relay (Memory Chains)

### Objective
Chain sub-agents through Slack-style multi-turn threads, validating that the final relay correctly records the conversation.

### Problem Statement

> A multi-agent workflow is passed through a Slack-like relay, and the final message must display an accurate, multi-entity summary of the full conversation.

### Deliverable

- Working relay folder: `exercise-3-relay/` containing all message files

### Starter

- `sessions/session-2/exercises/exercise-3-multi-agent/starter.md`
- `sessions/session-2/exercises/exercise-3-multi-agent/maze-diagram.md`

---

## Scoring

| | Criterion | Weight | Score |
|---|---|---|---|
| 1 | Prompt clarity — no ambiguity | 15% | |
| 2 | Correctness — outputs match spec | 30% | |
| 3 | Tool usage — right tools, right order | 20% | |
| 4 | Efficiency — fewer calls, less token waste | 15% | |
| 5 | Reusability — can you use this template tomorrow? | 20% | |

**Target: >70/100.** Everything above 70 is genuinely usable in production.

---

## Submission

Push your completed exercise folder to this repo:

```bash
git add exercise-N/
git commit -m "Exercise N: [your name]"
git push origin main
```

---
