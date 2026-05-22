# Prompt Templates — Session 2

Reusable JSON + Markdown files for each agent type. Copy, fill in, and run.

---

## Quick-Start

```bash
# from the repo root
cp prompts/templates/react.json prompts/templates/your-project.json
# edit values, then use with your LLM client
```

---

## Available Templates

| File | Pattern | Use When |
|---|---|---|
| [`react-system.md`](react-system.md) | ReAct loop | Simple task + tools |
| [`react-user-turn.md`](react-user-turn.md) | ReAct user message | Query seeding |
| [`supervisor-routing.md`](supervisor-routing.md) | Router / Supervisor | Multi-agent orchestration |
| [`multi-agent-delegate.md`](multi-agent-delegate.md) | Delegate pattern | Work splitting between agents |
| [`plan-breakdown.md`](plan-breakdown.md) | Plan-and-Execute | Research / report generation |
| [`self-reflect.md`](self-reflect.md) | Reflexion / Self-critique | High-quality creative output |

---

## Master Prompt Template

```
SYSTEM: You are a {{ role }}. You have access to these tools: {{ tools }}.
Your job is to {{ do_work }}.
Constraints: {{ do_not_and_do }}
Output format: {{ format }}

---
Start:
