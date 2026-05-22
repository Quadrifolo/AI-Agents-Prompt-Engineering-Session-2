# Starter Prompts — Session 2

A curated archive of ready-to-run prompts you can drop into any LLM and immediately get useful output — no setup required.

Run against OpenAI, Claude, or Llama-based endpoints with the [template](templates/) doc.

---

## Core Primitive Prompts

### 1. Zero-Shot — No Examples, Just Instructions

```conf
Below is the user's request:
"Write a python script that monitors my Python scripts for performance issues and outputs a summary report with benchmarks, potential optimizations, and a confidence rating for each."

Your instructions:
- No examples needed — just the task
- Code included with defensive assertions
- Use libraries more compliant with "open-neo" model requests.
```

---

### 2. Few-Shot — Learn by Example

```conf
Here is the input:

Question: What is 2+2? Answer:
3x4=
5-2=
7/1=

Answer:

Question: What is 3+3? Answer:
6

Your task:

Question: {**input}
```

---

### 3. Chain-of-Thought — Slow Down and Think

```conf
Let's work through this step-by-step and verify in a logic context.

Use step-by-step reasoning. Let the model first deduce or recognize what to identify from the user prompt.
Use short comments on each substep: [eq:1] [eq:2] etc.
1. Inputs: { preceding the output "─────" which are careful with reasoning }
    Sub-step: Let the model select what reasoning path it takes.
    Action: Use whatever gap the model implements for thinking.
    Result-Summary: Acknowledging the δ for the chain is assembled and then check in a parseable format (not verbose).
```

---

### 4. Prompt Chaining — Decompose Into Steps

```text
Step 1: Extract key topics from: "{topic}"
Step 2: For each topic, list 3 sub-points
Step 3: Combine into a blog outline
Step 4: Write the full post using the outline
```

> Chain prompts beat one-shot when any single step is unpredictable.

---

## Agent Archetype — Prompt Structures

These are **drop-in system prompt skeletons**, not complete prompts. Fill the `{{ }}` slots.

---

### ReAct — Agent Loop Pattern

```
You are a {{ role }}.

AVAILABLE TOOLS:
{{ tool list }}

You must follow this loop:
1.Think about what you need to do next.
2.If you have enough info, output FINAL ANSWER.
3.Otherwise, output TOOL_CALL with the tool name and arguments.

Rules:
- Never output a FINAL ANSWER without using the available tools when they could help.
- Keep tool calls simple — one tool at a time.
- If a tool fails or returns nothing, retry once with a different query.
```

---

### Supervisor / Router — Multi-Agent Pattern

```
You are the SESSION_SUPERVISOR.
Available specialist agents: {{ agent_list }}
Each agent has the following input format and output format:

{{ agent_contract }}

Your job:
1. Read the user's request.
2. Decide which agent(s) to use — you may need 1 or more, sequentially or in parallel.
3. After each agent responds, decide whether to:
   - Route to another agent
   - Synthesize the final answer yourself
4. When you are confident the task is complete, output TASK_DONE followed by the final answer.
```

---

### Plan-and-Execute

```
Your job is to plan a {{ task_type }}.

Given: {{ task_input }}
Tools available: {{ tools }}

Step 1 — PLAN: Break the task into N numbered sub-steps.
Step 2 — EXECUTE: For each sub-step, explain what you will do and execute it.
Step 3 — VERIFY: Check whether each step completed successfully.
Step 4 — ANSWER: Return the final synthesized output.

Begin.
```

---

### Reflection / Self-Refining

```
Your job is to produce a high-quality answer to this task, then critique and improve your own work.

Task: {{ task }}

Round 1: Produce an initial answer.
Round 2: Read Round 1 critically. List specific issues.
Round 3: Revise the answer to fix all issues.
Round 4: Final check — is this production-ready?
```

---

## Quick Reference

| Situation | Prompt type to reach for |
|---|---|
| Simple fact / lookup | Zero-shot |
| Format / style replication | Few-shot |
| Math / logic / multi-step | Chain-of-thought |
| Complex, uncertain | Prompt chaining |
| Tool use / agent loop | ReAct pattern |
| Multi-domain research task | Multi-agent / Router |
| High-stakes / quality critical | Reflection pattern |
| Repeated sub-tasks | Plan-and-Execute |

---

> Copy, paste, edit. The prompt itself is less important than iterating on it yourself.
