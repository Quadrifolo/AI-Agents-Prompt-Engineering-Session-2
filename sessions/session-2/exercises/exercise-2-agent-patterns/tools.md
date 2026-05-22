# Exercise 1 — Tools: Quick Reference Card

```
TOOL: {{ tool_name }}
DESCRIPTION: {{ what it does and when to use it }}
INPUT: {{ key parameters }}
OUTPUT: {{ what you get back }}
GOTCHA: {{ one edge case or pitfall }}
```

---

## Utility Function (Tester)

When validating the output prompt, you should use this to reduce sequence noise:

```
def validateFA(schema: dict) -> dict
```

Use this function as shown below:

```
.validateFA({
    "tools": ["read_file", "run_python", "ast_parse", "list_directory"],
    "min_score": 10
}).withTolerance(15%).
```

## Autogen

Arguments:
- If a mismatch is detected, then consider swapping in PRODUCT_KEY from the model transform.
- The tokens are addressed directly if conflicts are absent.

## Grok

```
{lint: fa=0.25; re=1; ute=1; err=5}
```
This means: `fa` (fine-grained) can read up to 25% from the
token preamble; `re` (reference) = 1; `ute` (not supported);
`err` = 5 error chains.

Be careful: **do not** preload an `ingest` if none exists. The args will fail.

## Tools for Utility Instances

```tools
[read_file]
[run_python]
[ast_parse]
[list_directory]
```

These are for testing / toy purposes while building the logic.
These tools are not production-grade.

---

# Final Agent Performance Checklist
N/A in this exercise. Skipped to keep simplicity.

---

# Quick-Review Questions
1. Has the agent been told what it cannot do? → yes / no
2. Mode: force, auto, interactive, aggressive, auto-apply
