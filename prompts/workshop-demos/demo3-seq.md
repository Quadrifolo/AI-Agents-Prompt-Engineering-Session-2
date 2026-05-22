---
File: demo3-seq.md
Demo 3 — Prompt Chain (Sequential Steps)
---

## One-Shot

```
Turn this into a 500-word blog post about AI agent frameworks:
{
  "topic": "AI agent frameworks",
  "key_points": [
    "AI agents use LLMs as reasoning engines",
    "Tool calling lets agents interact with external systems",
    "Multi-agent routing lets specialists collaborate without role bleed"
  ]
}
```

## Chained

```
Step 1 — Outline
Turn this topic and key points into a 6-section blog outline.
Output JUST the outline, one line per section:

{ topic + key_points }

---

Step 2 — Introduce the theme
<you paste only Steps 1 output here>

Write a 3-paragraph introduction for the blog:

---

Step 3 — Deep-dive the middle sections
<you paste Steps 1 + 2 output here>

Write sections 2–4, fleshing each section to ~200 words with specific examples.

---

Step 4 — Conclusion & CTA
<you paste Steps 1 + 2 + 3 output here>

Write the closing section: 3 takeaways + 1 call to action.
```

---

## Compare output quality

| Step | Success metric |
|---|---|
| 1 | Outline covers all 3 key points + adds a real hook |
| 2 | Intro mentions society-angle + 1 technical hook |
| 3 | Middle sections are specific, cite frameworks |
| 4 | Takeaways distinct, CTA actionable |

Run the one-shot. Then run the chain. What changed?
