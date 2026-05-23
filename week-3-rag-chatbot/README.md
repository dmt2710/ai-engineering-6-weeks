# Week 3 — 🚀 Project 2: Customer Support RAG Chatbot

**Goal:** Ship a RAG chatbot over a documentation set you actually care about, with at least one evaluation metric.

**Time:** 6-7 hours.

---

## Daily checkboxes

### Day 3.1 — Advanced RAG concepts (1.5h)
- [ ] DeepLearning.AI: "Building and Evaluating Advanced RAG Applications" — Lessons 1-3 (free to audit)
  - https://www.deeplearning.ai/short-courses/building-evaluating-advanced-rag/
- [ ] Take notes in `notes/rag_techniques.md`: naive vs sentence-window vs auto-merging retrieval — when to use each

### Day 3.2 — Agentic RAG intro (1h)
- [ ] DeepLearning.AI: "Building Agentic RAG with LlamaIndex" — Lessons 1-2
  - https://www.deeplearning.ai/short-courses/building-agentic-rag-with-llamaindex/
- [ ] Note: what's the difference between RAG and agentic RAG?

### Day 3.3 — Build a baseline RAG (2h)
- [ ] Pick a docs set: Postgres, Tailwind, Django, Next.js — anything you use
- [ ] Download 10-20 markdown/PDF docs into `data/`
- [ ] Build minimal LlamaIndex + ChromaDB pipeline (see `rag_skeleton.py`)
- [ ] Ask it 5 real questions, save outputs to `assets/baseline_qa.md`
- [ ] **Commit**

### Day 3.4 — PEFT / LoRA (1.5h)
- [ ] Read LoRA paper abstract + intro
  - https://arxiv.org/abs/2106.09685
- [ ] Run the HF PEFT quickstart
  - https://huggingface.co/docs/peft/quicktour
- [ ] **Commit** `notebooks/peft_quickstart.ipynb`

### Day 3.5 — Prompt engineering (1h)
- [ ] Anthropic's interactive prompt engineering tutorial
  - https://github.com/anthropics/courses/tree/master/prompt_engineering_interactive_tutorial
- [ ] Complete exercises 1-5
- [ ] Apply 1-2 techniques to improve your RAG's system prompt

---

## 🚀 Weekend ship — Project 2: Customer Support Chatbot

### Required
- [ ] Ingests your chosen docs into a vector store
- [ ] Has a Gradio or Streamlit chat UI
- [ ] Cites sources in each answer
- [ ] Evaluation: run RAGAS on at least 10 Q&A pairs, report **context precision** or **faithfulness**
- [ ] Deployed publicly (HF Spaces / Streamlit Cloud)

### Stretch
- [ ] Use sentence-window or auto-merging retrieval (not just naive)
- [ ] Add a "I don't know" path when retrieved context is weak
- [ ] Hybrid search: BM25 + dense vectors

### Deliverables
- [ ] README with eval numbers
- [ ] Tag: `git tag -a v2-rag-chatbot -m "Project 2 shipped"`

---

## Self-check

Answer in `journal/week-3-checkpoint.md`:

1. Why does naive RAG fail? Name 3 specific failure modes + a technique for each.
2. What does an embedding actually represent?
3. When is fine-tuning better than RAG, and vice versa?
4. What is "context precision" measuring in RAGAS?

---

## Stuck?

- **Embeddings slow?** Use a small model like `all-MiniLM-L6-v2` (sentence-transformers).
- **Bad retrieval quality?** Check your chunk size — try 256, 512, 1024 tokens.
- **No GPU for embeddings?** Use OpenAI's `text-embedding-3-small` ($0.02 per 1M tokens — pennies for 20 docs).
