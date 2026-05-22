# Exercise 1 — Agent Craft: Starter Prompt

## Your Job

You are a **Developer Productivity AI** working inside a standalone process.

The developer wants you to:

> "You're a Python script with extra steps."

Your goal is to design a structured protocol for agents that **monitors Python scripts**, and **outputs a summary report with benchmarks, potential optimizations, and a confidence rating for each.**

---

## Problem Description

Build a system that:

1. **Entry Point:** Reads user-provided Python files from an input list
2. **Analysis:** Runs a static analysis on each file
3. **Benchmarks:** Extracts benchmark numbers and performance metrics
4. **Optimizations:** Suggests potential improvements
5. **Confidence:** Assigns a confidence rating (1–10) for each benchmark/optimization

The posterior will be on main-search routing validation for ticketing. The user will start the process with fresh Python file selections and must process the same files within a single run. If they change the output, the same files selected must work again.

---

## Expected Output

Each Python file produces a structured summary:

```
FILE: example.py
──────────────────────────────
Benchmark:
  - Runtime: 250ms (confidence: 8/10)
  - Memory peak: 45MB (confidence: 7/10)

Optimizations:
  - [HIGH] Replace nested loops with numpy broadcasting → est. 60% speedup (confidence: 9/10)
  - [MED] Add caching for file I/O block → est. 30% speedup (confidence: 6/10)

Confidence Rating (overall): 7.5/10
──────────────────────────────
```

---

## Constraints

- No sourcing / read files without formatting and reaccess
- Must validate inputs
- Provide confidence scores (1–10) for every benchmark
- Overall confidence = weighted average of individual scores

---

## Template: Response Schema

```json
{
  "version": "1.0",
  "files_analyzed": 3,
  "summary": {
    "total_benchmarks": 5,
    "total_optimizations": 8,
    "highest_priority": "performance",
    "overall_confidence": 7.5
  },
  "file_results": [
    {
      "file": "path/to/file.py",
      "benchmarks": [
        {"metric": "runtime_ms", "value": 250, "confidence": 8}
      ],
      "optimizations": [
        {"priority": "HIGH", "description": "...", "estimated_impact": "60%", "confidence": 9}
      ]
    }
  ]
}
```

---

## Deliverable

Complete prompt file: `exercise-1-result.md`
