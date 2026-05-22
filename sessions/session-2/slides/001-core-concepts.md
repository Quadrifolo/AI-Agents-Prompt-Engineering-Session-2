# Slide 2 — Key Concept
## Core Concepts

An LLM alone is a text generator.
An **agent** is an LLM wrapped in a loop with three things:

```
┌─────────────────────────────────────────┐
│                                         │
│  ┌──────────┐    ┌──────────┐         │
│  │   Task   │───▶│   LLM    │         │
│  └──────────┘    └────┬─────┘         │
│                       │                │
│              ┌────────▼────────┐       │
│              │  Tool / Memory  │       │
│              └────────┬────────┘       │
│                       │                │
│              ┌────────▼────────┐       │
│              │  Decision Loop  │       │
│              └────────┬────────┘       │
│                       │                │
│              ┌────────▼────────┐       │
│              │      Done?      │──No──▶│
│              └────────┬────────┘       │
│                        Yes              │
│              ┌────────▼────────┐       │
│              │     OUTPUT      │       │
│              └─────────────────┘       │
│                                         │
└─────────────────────────────────────────┘
```

**The three ingredients:**

1. **Reasoning** — The LLM thinks about what to do next
2. **Tools** — External APIs, search, code execution, file I/O
3. **Memory** — What happened last turn, context window carries state

> Without all three, you don't have an agent — you have a chatbot with extra steps.

---

**The simplest agent loop (pseudocode):**
```
for step in max_steps:
    response = llm(instructions + task + history + tools)
    if response.is_final_answer: break
    tool_result = execute(response.tool_call)
    history.append(tool_result)
return response
```

---

⚡ [Up]* → [001-intro.md](000-intro.md) | [Down]* → [003-tool-use.md](003-tool-use.md)
