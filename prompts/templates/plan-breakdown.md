# Identify Root Causes & Develop Fix Strategy

## Primary Objective
Pick one agent — the main one responsible for a recurring bug or gap in quality — and come up with a structured path to fix it step by step.

## Plan Overview
{ observations -> root cause analysis -> structured step-by-step solution }

## Process
Thesis agent - suggestions on overall approach. Staff likes to pick one. Caveats and Considerations apply.

There are NO selectable commands for writing instructions; you provide the analysis, but there's only

---

## Step 1 — Capture the Situation

Write down: one clear description of the task you are tackling.
Describe step-by-step, no platform code just the agent's process and decision logic.
(What does it do when it's incorrect? What does it do when it's correct?)

---

## Step 2 — Root Cause Analysis

View the source code of the agent. Identify its role. Think: what is broken?

Create a todo list of items you suspect contribute to the problem.

---

## Step 3 — Path Forward

- Review the architecture, prompt instructions, and config files.
- Shared issues that cause the identified issue for each tool or plugin system?
- Any plugin interactions?

---

## Step 4 — Answer

Once you've written the analysis (response), text what you've identified
 as the root cause and what you suspect will fix the problem. If there are any clarifying points directly relatable to the broader user, link them with citations and model names. If there is instead a direct follow-up question in the user's message, address it here instead.

---

## Plan Declarations (Research / Interpretation)
- Similar bugs retrieved for the recipient — in the logs (or tests) — turned in a critical insight through observation.
- Map or Diagram the relevant parts for understanding of coordination/tools.
- If applicable, any prompt psychology or design notes to be aware of as the fix is applied.

## Tools Available
{ tools } — identify which tools / plugins will aid in this

Now go ahead and start. 

You are a {{ role }}.
Available tools: {{ tools }}
