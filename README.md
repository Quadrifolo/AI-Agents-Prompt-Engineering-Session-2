# AI Agents & Prompt Engineering — Session 2

> **AI-Agents-Prompt-Engineering-Session-2**
> A hands-on workshop for thinking clearly about AI agents, how to talk to them, and how to make them useful.

---

## What This Repo Contains

| Folder | Contents |
|---|---|
| `sessions/session-2/` | Session agenda, slides, exercise walkthroughs |
| `prompts/` | Starter prompts, templates, workshop demos |
| `resources/` | Links to tools, papers, frameworks, and key reading |
| `assets/` | Diagrams, architecture sketches, visual aids |

---

## Session 2 Theme

**"From Chatbot to Agent — Building Things That Actually Do Work"**

Session 1 covered prompt-fundamentals. Session 2 moves up a level: *agents that can plan, use tools, delegate, and iterate without hand-holding.*

---

## Slides

Cast this repo's `sessions/session-2/slides/` deck from GitHub:
- `000-intro.md` — Opening: why agents are different from LLM calls
- `001-core-concepts.md` — LLMs as reasoning engines; the assistant loop
- `002-tool-use.md` — Function calling, tool schemas, permission boundaries
- `003-agent-patterns.md` — The 4 agent archetypes (ReAct, PlanAndExecute, Reflexion, Multi-Agent)
- `004-designing-agents.md` — Prompt structure, memory, guardrails
- `005-delegation.md` — When to sub-agent, when not to
- `006-workshop-exercises.md` — Three hands-on exercises
- `007-further-reading.md` — Curated reading list

Open slides in **GitPitch** / **Slidev** / Markdown viewer of your choice.

---

## Resources at a Glance

| Category | Link |
|---|---|
| **Tool Calling Spec** | [OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling) |
| **LangChain 101** | [LangChain Docs](https://python.langchain.com/docs/get_started/introduction) |
| **CrewAI** | [CrewAI GitHub](https://github.com/crewAIInc/crewAI) |
| **AutoGen** | [AutoGen GitHub](https://github.com/microsoft/autogen) |
| **Agent Patterns Paper** | [ChatDev / MetaGPT — SWE-Bench Paper](https://arxiv.org/abs/2307.13824) |
| **Zoo/Benchmark** | [LEADERBOARD — tjb1/agent-benchmarks](https://github.com/TheInteractionDesignFoundation/agent-leaderboard) |
| **Prompt Engineering Guide** | [promptingguide.ai](https://www.promptingguide.ai) |
| **MCP** | [Model Context Protocol](https://modelcontextprotocol.io) |

---

## Before You Start

```bash
# Python 3.10+ recommended
pip install openai anthropic langchain langchain-openai crewai

# Or via container
docker compose up -d
```

---

## Quick-Start Index

- **[Starter Prompts](prompts/starter/README.md)** — Zero-shot, few-shot, CoT, and prompt-chaining templates
- **[Workshop Exercises](sessions/session-2/exercises/README.md)** — Three progressive exercises from prompt craft → multi-agent workflow
- **[Key Resources](resources/README.md)** — Curated reading & tooling links
