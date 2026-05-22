---
File: demo2-cot.md
Demo 2 — Chain-of-Thought (CoT)
---

## Without CoT

```
A store has:
- 48 apples
- 3 times as many oranges as apples
- 20 fewer bananas than oranges

A customer buys:
- 15 apples
- Half the oranges
- All the bananas

How many pieces of fruit remain?
```

## With CoT

```
A store has:
- 48 apples
- 3 times as many oranges as apples
- 20 fewer bananas than oranges

A customer buys:
- 15 apples
- Half the oranges
- All the bananas

Let's work through this step by step.

Step 1 — Calculate the starting quantity of each fruit type.
Step 2 — Calculate what the customer bought.
Step 3 — Subtract sold from stock, giving the remaining tally.

Answer:
```

---

## CoT General Form

```
Let's work through this:
Step 1 — [what to compute]
Step 2 — [what to compute]
Step 3 — [what to compute]
Answer:
```

**Apply this format to this new problem:**

```
A village has a well that fills in:
- 3 hours on sunny days
- 5 hours on cloudy days
- 8 hours on rainy days

Over 30 days:
- 18 are sunny
- 8 are cloudy
- 4 are rainy

How many days in total does it take to fully fill the well twice?
```

Run both prompts (with and without CoT) and compare.
