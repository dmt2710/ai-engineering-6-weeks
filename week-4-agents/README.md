# Week 4 — 🚀 Project 3: Ask-the-Web Agent (Perplexity-style)

**Goal:** Ship an agent that takes a question, searches the web, and answers with citations.

**Time:** 7 hours. The most fun week. Don't skimp.

---

## Daily checkboxes

### Day 4.1 — Agent patterns (1h)
- [ ] Read Anthropic's "Building Effective Agents" (twice — it's that important)
  - https://www.anthropic.com/research/building-effective-agents
- [ ] In `notes/agent_patterns.md`, list 5 patterns (routing, prompt chaining, parallelization, orchestrator-workers, evaluator-optimizer) — which fits your project?

### Day 4.2 — HF Agents Course, Unit 1 (1.5h)
- [ ] https://huggingface.co/learn/agents-course/unit1/introduction
- [ ] Complete the unit quiz
- [ ] **Commit** any notebooks you create

### Day 4.3 — Build with smolagents (2h)
- [ ] HF Agents Course Unit 2: smolagents
  - https://huggingface.co/learn/agents-course/unit2/introduction
- [ ] Build a tool-calling agent that uses a calculator and a web search tool
- [ ] **Commit** `notebooks/first_agent.ipynb`

### Day 4.4 — Model Context Protocol (1h)
- [ ] HF MCP Course Unit 1: https://huggingface.co/learn/mcp-course/unit1/introduction
  - OR Anthropic MCP intro: https://docs.anthropic.com/en/docs/build-with-claude/computer-use
- [ ] In `notes/mcp.md`, answer: what problem does MCP solve in one sentence?

### Day 4.5 — ReAct + Reflexion (1.5h)
- [ ] Read ReAct paper abstract + Sec 2-3 only
  - https://arxiv.org/abs/2210.03629
- [ ] Read Lilian Weng's "LLM Powered Autonomous Agents"
  - https://lilianweng.github.io/posts/2023-06-23-agent/
- [ ] In `notes/react_reflexion.md`: one paragraph per pattern

---

## 🚀 Weekend ship — Project 3: Ask-the-Web Agent

### Required
- [ ] Takes a natural-language question
- [ ] Searches the web (use **Tavily** free tier — https://tavily.com)
- [ ] Fetches and reads top 3 results
- [ ] Returns a synthesized answer with **inline citations** ([1], [2], etc.)
- [ ] Has a chat UI (Gradio or Streamlit)
- [ ] Deployed publicly

### Stretch
- [ ] Follow-up question loop (multi-turn conversation that remembers context)
- [ ] Self-critique: agent rates its own answer and re-tries if low quality
- [ ] Show its reasoning trace in the UI (collapsible)

### Deliverables
- [ ] Public URL
- [ ] README with architecture diagram (draw with mermaid or excalidraw)
- [ ] Demo video or 3 example queries with screenshots
- [ ] Tag: `git tag -a v3-web-agent -m "Project 3 shipped"`

---

## Self-check

Answer in `journal/week-4-checkpoint.md`:

1. What's the difference between a workflow and an agent? When would you choose each?
2. What does "tool calling" mean — what does the LLM actually return?
3. Why does ReAct interleave Thought / Action / Observation?
4. What's the failure mode of an agent that loops forever, and how do you prevent it?

---

## Stuck?

- **Agent hallucinating tools that don't exist?** Lower temperature, sharpen your tool descriptions.
- **Tool calls fail silently?** Print every tool input/output. Always.
- **Token costs spiking?** Cache web fetches, limit max iterations to 5.
