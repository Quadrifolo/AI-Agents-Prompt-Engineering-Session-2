---
File: demo1-zeroshot.md
Demo 1 — Zero-Shot vs. Few-Shot
---

## Zero-Shot Prompt

```
Write a review of the new Python web framework FastAPI for a tech blog.
```

## Few-Shot Prompt

```
Your job is to write short tech-blog reviews of developer tools.

Here are two examples:

Example 1:
Tool: Rust 1.80
Quick take: The new async trait syntax finally lands. If you've fought borrow-checker errors on async code before, this release feels like someone greased the friction.
Verdict (1-10): 8/10. Let the ecosystem catch up.

Example 2:
Tool: Supabase Edge Functions
Quick take: Run JS/TS functions at the edge without deploying a separate server. Cold starts are near-instant. Auth, DB, and storage all in the same control plane. Great DX; pricing is still creaky for high-volume.
Verdict (1-10): 7.5/10. Watch the pricing page.

Now write one for the tool below using this exact format. Be specific.

Tool: FastAPI
```

---

## Comparison Questions

1. Which prompt produces a more specific, useful output?
2. Which format is easier to maintain at scale?
3. What happens if you provide *no* format anchors in the few-shot?

Compare outputs and discuss.
