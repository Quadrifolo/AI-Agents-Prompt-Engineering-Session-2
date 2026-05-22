# Repo Structure — Full File Map

```
AI-Agents-Prompt-Engineering-Session-2/
│
├── README.md                          ←  Top-level overview, quick links
├── .gitignore
├── requirements.txt/env                ←  Install dependencies (local), env variables
├── session-agenda.md                   ←  Session 2 run-of-day
│
├── sessions/
│   └── session-2/
│       │
│       ├── slides/                    ═══  Deck (7 slides)
│       │   ├── 000-intro.md           ←  Opening, agenda, why agents
│       │   ├── 001-core-concepts.md   ←  The agent loop explained
│       │   ├── 002-tool-use.md        ←  Tool schemas, safeguards
│       │   ├── 003-agent-patterns.md  ←  4 archetypes with comparisons
│       │   ├── 004-designing-agents.md ←  Prompt structure, memory types, anti-patterns
│       │   ├── 005-workshop-exercises.md ←  3 exercises with scoring
│       │   └── 007-further-reading.md ←  Curated reading list
│       │
│       └── exercises/                 ═══  Hands-on exercises
│           ├── README.md              ←  Exercise overview table
│           │
│           ├── exercise-1-crafting-prompts/
│           │   ├── starter.md         ←  Exercise 1 problem statement
│           │   └── tools.md           ←  Tool schema reference + validation checklist
│           │
│           ├── exercise-2-agent-patterns/
│           │   ├── starter.md         ←  Problem statement
│           │   ├── maze-diagram.md    ←  Maze layout & rules
│           │   ├── agent-status-template.md  ←  Team status table
│           │   └── tools.md           ←  Agent coordination rules & APIs
│           │
│           └── exercise-3-multi-agent/
│               ├── starter.md        ←  Pointer relay spec
│               └── maze-diagram.md   ←  Relay flow diagram
│
├── prompts/
│   ├── starter/                       ═══  Zero-shot / few-shot / CoT / Chain
│   │   ├── README.md
│   │   └── prompts.md                ←  Complete starter prompt library
│   │
│   ├── templates/                     ═══  Reusable agent prompt templates
│   │   ├── README.md
│   │   ├── react-system.md           ←  ReAct system prompt template
│   │   ├── supervisor-routing.md     ←  Router / Supervisor template
│   │   ├── multi-agent-delegate.md   ←  Delegation (IECP v2) template
│   │   ├── plan-breakdown.md         ←  Plan-and-Execute template
│   │   └── self-reflect.md           ←  Reflexion / Self-reflection template
│   │   └── plans/
│   │       └── tasks.md              ←  Task structures: sub-agent + output map
│   │
│   └── workshop-demos/                ═══  5 runnable demo prompts
│       ├── README.md
│       ├── prompt-runner.py           ←  LLM execution helper (Python)
│       ├── demo1-zeroshot.md          ←  Zero vs. few-shot comparison
│       ├── demo2-cot.md               ←  Chain-of-thought
│       ├── demo3-seq.md               ←  Sequential prompt chain
│       ├── demo4-react-loop.md        ←  ReAct tool loop
│       └── demo5-router.md            ←  Multi-agent router
│
└── resources/
    └── README.md                       ═══  Curated tool, framework & paper links
```

---

## How to Git-Clone
```bash
git clone https://github.com/Quadrifolo/AI-Agents-Prompt-Engineering-Session-2.git
```

## How to Install Dependencies
```bash
pip install -r requirements.txt
cp .env.example .env   # add your LLM_API_KEY
```

## Order to Use These Files

1. Open `sessions/session-2/slides/000-intro.md` through to `007-further-reading.md`
2. Get your API key ready → run `demo1-zeroshot.md` through `demo5-router.md`
3. Pick your spot on `sessions/session-2/exercises/README.md`
4. If out of demos, reach for `prompts/starter/prompts.md` — there's a match for every task
