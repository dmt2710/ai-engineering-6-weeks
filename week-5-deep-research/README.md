# Week 5 — 🚀 Project 4: Deep Research Agent with Reasoning Models

**Goal:** Multi-step research agent: decomposes a hard question, parallelizes sub-queries, synthesizes. Run at least one reasoning model locally.

**Time:** 6-7 hours.

---

## Daily checkboxes

### Day 5.1 — DeepSeek-R1 (1.5h)
- [ ] Read DeepSeek-R1 paper, Sec 1-3 only (skip RL math)
  - https://arxiv.org/abs/2501.12948
- [ ] In `notes/r1.md`: how does R1 differ from a normal LLM? What is "reasoning" in this paper?

### Day 5.2 — Reasoning landscape (1h)
- [ ] Lilian Weng's "Why We Think" — https://lilianweng.github.io/posts/2025-05-01-thinking/
- [ ] Notes on: CoT, ToT, parallel sampling, self-refinement

### Day 5.3 — Sebastian Raschka's reasoning model series (1h)
- [ ] https://magazine.sebastianraschka.com (search "reasoning model")
- [ ] One key insight in `journal/week-5.md`

### Day 5.4 — LangGraph (2h)
- [ ] https://langchain-ai.github.io/langgraph/tutorials/
- [ ] Build a multi-node graph: planner -> researcher -> writer
- [ ] **Commit** `notebooks/langgraph_basics.ipynb`

### Day 5.5 — Local model deployment (1h)
- [ ] Install Ollama: https://ollama.com
- [ ] Pull a reasoning model: `ollama pull deepseek-r1:7b` (or `gpt-oss:20b` if you have the RAM)
- [ ] Run a query, screenshot the `<think>...</think>` tokens
- [ ] Save to `assets/local_inference.png`

---

## 🚀 Weekend ship — Project 4: Deep Research Agent

### Required architecture
```
User question
   ↓
[Planner] decomposes into 3-5 sub-questions
   ↓
[Sub-agent pool] in parallel: each does search + read
   ↓
[Synthesizer] combines findings into a report
   ↓
[Critic] checks completeness; loops if incomplete
   ↓
Final report with citations
```

- [ ] Built with LangGraph
- [ ] Each node prints what it's doing (transparency builds trust)
- [ ] Outputs a markdown report with citations
- [ ] At least one node uses a reasoning model (R1 distill, o3-mini, or local gpt-oss)

### Stretch
- [ ] Add a "depth slider" (shallow / medium / deep) that controls iterations
- [ ] Cache search results to avoid duplicates across sub-agents
- [ ] Render the LangGraph DAG in the UI

### Deliverables
- [ ] Demo a real question you care about
- [ ] README explains the graph architecture (mermaid diagram!)
- [ ] Tag: `git tag -a v4-deep-research -m "Project 4 shipped"`

---

## Self-check

Answer in `journal/week-5-checkpoint.md`:

1. What does "inference-time scaling" mean and why does it matter?
2. Difference between Chain-of-Thought, Tree-of-Thoughts, and self-refinement?
3. Why would you want a reasoning model for the *planner* node, but maybe not for the *writer*?
4. When is parallelization a bad idea in an agent?

---

## Stuck?

- **Local model too slow?** Use a smaller distill (`deepseek-r1:1.5b`) or use OpenAI's `o4-mini` for the reasoning node.
- **Sub-agents fan out too much?** Cap parallelism to 3, cap total searches per run.
- **Final report is shallow?** Critic node prompt needs work — make it specific about what "complete" means.
