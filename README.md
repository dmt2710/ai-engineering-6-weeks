# 🧠 AI Engineering: 6-Week Self-Directed Curriculum

A free, project-based path that mirrors the ByteByteGo AI Engineering cohort. Built for someone with Python skills but new to ML.

**Total time:** ~30-40 hours over 6 weeks (4-6 hrs/week), plus an optional Week 0.
**Outcome:** 5 shipped projects + 1 capstone, deployed publicly.

---

## 📅 Schedule at a glance

| Week | Project | Stack | Status |
|---|---|---|---|
| 0 | ML/DL foundations (optional but recommended) | PyTorch, math intuition | ⬜ |
| 1 | Tokenization + tiny language models | nanoGPT-style | ⬜ |
| 2 | **Project 1:** LLM Playground | nanoGPT + Gradio | ⬜ |
| 3 | **Project 2:** Customer Support RAG Chatbot | LlamaIndex + Chroma + RAGAS | ⬜ |
| 4 | **Project 3:** Ask-the-Web Agent | smolagents + Tavily + MCP | ⬜ |
| 5 | **Project 4:** Deep Research Agent | LangGraph + reasoning models | ⬜ |
| 6 | **Project 5:** Multimodal + Capstone | Diffusers + your choice | ⬜ |

---

## 🎯 How to use this repo

1. **Fork it** and make it public. Your green commit graph is part of your portfolio.
2. **Work week-by-week.** Each week folder has its own README with daily checkboxes.
3. **Commit every day**, even broken code. `git commit -m "wip: confused about KV cache"` is fine.
4. **Journal daily** in `journal/`. Three lines: learned / confused / next.
5. **Ship every weekend.** Deploy to Hugging Face Spaces, Streamlit Cloud, or Render free tier.
6. **Tag releases** when you ship a project: `git tag v1-llm-playground`.

---

## ⚙️ Setup (do this once before Week 1)

```bash
# Clone your fork
git clone https://github.com/<you>/ai-engineering-6-weeks.git
cd ai-engineering-6-weeks

# Python env (3.10+ recommended)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Base dependencies (per-week extras live in each week folder)
pip install -r requirements.txt

# Get free accounts ready
# - Hugging Face: https://huggingface.co/join
# - OpenAI or Anthropic API (a few dollars covers the whole 6 weeks)
# - Tavily Search API (free tier): https://tavily.com
# - GitHub (you already have this if you're reading this)
```

You'll also want a free GPU for Weeks 2 and 6. Options:
- **Google Colab** (free T4, time-limited)
- **Kaggle Notebooks** (free T4/P100, 30 hrs/week)
- **Lightning Studios** free tier
- **Modal** has free credits

---

## 📐 Daily habits that make this work

1. **Time-box ruthlessly.** If a 90-min video takes you 3 hours, stop and commit. Move on.
2. **Code along** — don't just watch. Typing is the difference between learning and entertainment.
3. **Skip math you can't follow** on first read. Come back later. Building intuition first beats deriving equations.
4. **Use an LLM as your TA.** Ask it to explain errors and concepts; don't ask it to write your code.
5. **Join one community.** Hugging Face Discord, r/LocalLLaMA, or any AI Discord. Free accountability.

---

## 🚦 Honest expectations

- Week 2 (building nanoGPT) is the hardest. Budget extra time.
- You will not understand everything deeply by week 6. You'll have 5 working projects and enough vocabulary to keep learning.
- The goal is **breadth + portfolio**, not mastery. Mastery comes in year 2+.
- If you fall behind, drop the **stretch** items first; never skip the weekend ship.

---

## 📁 Repo structure

```
ai-engineering-6-weeks/
├── README.md                    # you are here
├── requirements.txt             # base deps
├── week-0-foundations/
├── week-1-llm-foundations/
├── week-2-build-gpt/            # Project 1
├── week-3-rag-chatbot/          # Project 2
├── week-4-agents/               # Project 3
├── week-5-deep-research/        # Project 4
├── week-6-multimodal-capstone/  # Project 5 + Capstone
├── journal/                     # daily 3-line entries
└── resources/                   # cheat sheets, paper notes
```

Now go to `week-0-foundations/README.md` (or skip to `week-1-llm-foundations/README.md` if you're confident).
