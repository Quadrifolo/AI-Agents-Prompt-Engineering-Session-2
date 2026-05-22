# Exercise 1 — Available Tools

## Tool List

The following tools are available to your agent.
Describe each in your prompt — do not skip these in your write-up.

---

### `read_file`

```json
{
  "name": "read_file",
  "description": "Read a local Python file and return its source code",
  "parameters": {
    "path": "string — absolute or relative path to the Python file"
  }
}
```

**Example:**
```
Action: read_file
Arguments: {"path": "/workspace/src/main.py"}
```

---

### `run_python`

```json
{
  "name": "run_python",
  "description": "Execute a Python script and capture stdout/stderr plus timing",
  "parameters": {
    "script": "string — Python source code to execute",
    "timeout_seconds": "integer — max execution time (default: 30)"
  }
}
```

**Example:**
```
Action: run_python
Arguments: {"script": "import time; time.sleep(0.25); print('done')"}
```

---

### `list_directory`

```json
{
  "name": "list_directory",
  "description": "List files in a directory (non-recursive)",
  "parameters": {
    "path": "string — the directory path to list"
  }
}
```

---

### `ast_parse`

```json
{
  "name": "ast_parse",
  "description": "Parse Python source and return the abstract syntax tree summary (functions, classes, imports, complexity)",
  "parameters": {
    "source": "string — Python source code"
  }
}
```

**Return format:**
```json
{
  "functions": 5,
  "classes": 2,
  "imports": ["time", "numpy"],
  "avg_function_length": 28,
  "max_nesting_depth": 4,
  "complexity_score": "MED"
}
```

---

## Validation Checklist (15 points)

Run these against your final prompt using the tool list above:

| Check | Why it matters | Score |
|---|---|---|
| Tool list matches available list above | Agent knows what it can use | /3 |
| Instructions include input validation | Prevents bad paths | /3 |
| Instructions include confidence scores | Quality signals | /3 |
| Output schema is fully defined | Agent produces parseable JSON | /3 |
| Constraint injectable (`no sourcing, validate, score`) | Capability preservation | /3 |

Total: **/15**
