# Workshop Demos — Session 2

Five runnable demos illustrating each agent pattern. Copies live as `prompts/workshop-demos/`. Work through them in this order.

---

## Demo 1 — Zero-Shot → Few-Shot
**What it shows:** Prompt quality difference between bare-bones and example-rich prompts  
**Run it with:** `demo1-zeroshot.md`, `demo1-fewshot.md`  
**Expected outcome:** Few-shot wins on formatting and specificity  
**Time:** 10 min

---

## Demo 2 — Chain-of-Thought (CoT)
**What it shows:** Forcing the model to reason step-by-step improves reasoning tasks  
**Run it with:** `demo2-cot.md`  
**Try it yourself:** Compare with/without the CoT prefix  
**Expected outcome:** Significant improvement on multi-step logic  
**Time:** 10 min

---

## Demo 3 — Prompt Chain / Sequential
**What it shows:** Breaking a big task into 3–4 linked steps beats one-shot  
**Run it with:** `demo3-seq.md`  
**Expected outcome:** Cleaner structure; each step is independently useful  
**Time:** 15 min

---

## Demo 4 — ReAct Loop
**What it shows:** LLM as an agent that uses tools  
**Run it with:** `demo4-react-loop.md`  
**Tools used in this demo:** `web_search`  
**Expected outcome:** LLM calls tools, reads results, gives a sourced answer  
**Time:** 15 min

---

## Demo 5 — Multi-Agent Router
**What it shows:** Router splits work across specialised agents  
**Run it with:** `demo5-router.md`  
**Expected outcome:** Each agent's output is written to its own file; master reads and summarises  
**Time:** 20 min

---

## Running Demos

```bash
# Quick-start (Python script from Claude / GPT)
python3 prompt-runner.py prompts/workshop-demos/demo-N.md
```

**Output files:** after each demo, check `drafts/` for the agent's written results.

---

> Tip: Complete **Demo 1 → Demo 5** together. Each demo builds the pattern the exercise uses.
