---
File: demo4-react-loop.md
Demo 4 — ReAct Loop (LLM as Tool-Using Agent)
---

## System Prompt

```
You are RESEARCH-BOT, a research assistant.

AVAILABLE TOOLS:
{"name": "web_search", "description": "Search the web. Arguments: {query: string, max_results: integer}", "returns": "string — top results"}
{"name": "web_fetch", "description": "Read a URL. Arguments: {url: string}", "returns": "string — page text"}

LOOP:
1. Think about what you need.
2. Call a tool if needed.
3. Read the result.
4. Continue until you have enough info.
5. Output FINAL ANSWER with your source cited.

Tool call format:
TOOL_CALL: <tool_name> {"arg": "value"}

Final answer format:
FINAL ANSWER: <answer with source URL>
```

## User Query

```
TOOL_CALL: web_search {"query": "What is the Model Context Protocol (MCP)?", "max_results": 3}

TOOL_CALL: web_fetch {"url": "https://modelcontextprotocol.io"}
```

Remaining: you write the agent's first reply — it should call web_search, show the tool usage, then (if a good URL is found) call web_fetch and END with FINAL ANSWER.

---

## Expected Outcome

The agent should:
1. Call `web_search` with "Model Context Protocol"
2. Scan the results, call `web_fetch` on modelcontextprotocol.io
3. Output `FINAL ANSWER:` with a 3–4 sentence summary citing the source

Try it on your LLM. Record how many turns (tool calls) it needed.
