# Week 2 — 🚀 Project 1: LLM Playground

**Goal:** Ship a deployed LLM Playground app. You'll train a tiny GPT from scratch, then wrap it in an interactive UI.

**Time:** 6-7 hours. This is the hardest week. Budget extra.

---

## Daily checkboxes

### Day 2.1 — Build GPT, Part 1 (2h)
- [ ] Karpathy: "Let's build GPT: from scratch, in code, spelled out"
  - https://www.youtube.com/watch?v=kCc8FmEb1nY
- [ ] Code along in `notebooks/nanogpt.ipynb`
- [ ] Stop at ~halfway point — you should have attention working
- [ ] **Commit** progress

### Day 2.2 — Build GPT, Part 2 + training (1h)
- [ ] Finish the lecture
- [ ] Train your nanoGPT on TinyShakespeare for at least 5000 steps
- [ ] Save: loss curve screenshot in `assets/loss_curve.png`
- [ ] Save: 3 sample generations in `assets/samples.md`
- [ ] **Commit**

### Day 2.3 — Big picture (1h)
- [ ] Hugging Face LLM Course Chapters 1-2
  - https://huggingface.co/learn/llm-course/chapter1/1
- [ ] Add to `journal/week-2.md`: 3 things this clarified vs Karpathy's bottom-up view

### Day 2.4 — Post-training intuition (1.5h)
- [ ] Read InstructGPT paper abstract + intro + Section 3 only (skip the math)
  - https://arxiv.org/abs/2203.02155
- [ ] Watch a 15-min YouTube explainer on RLHF (search "RLHF explained")
- [ ] Write in `notes/sft_vs_rlhf.md`: one paragraph for each, in your own words

### Day 2.5 — Sampling strategies (0.5h)
- [ ] Read "How to generate text" — Hugging Face blog
  - https://huggingface.co/blog/how-to-generate
- [ ] In your nanoGPT, implement temperature, top-k, top-p
- [ ] Screenshot outputs for each into `assets/sampling_comparison.md`

---

## 🚀 Weekend ship — Project 1: LLM Playground

Wrap nanoGPT into a Gradio app with sliders for:
- Temperature
- Top-k
- Top-p / nucleus
- Max new tokens
- Seed

Deploy to **Hugging Face Spaces** (free): https://huggingface.co/spaces

### Deliverables
- [ ] Working app at a public URL
- [ ] README.md with: what it does, what model is loaded, screenshots
- [ ] LinkedIn or Twitter post (optional but recommended) — first portfolio piece!
- [ ] Tag: `git tag -a v1-llm-playground -m "Project 1 shipped"`

### Skeleton code to start

See `app_skeleton.py` in this folder.

---

## Self-check

Answer in `journal/week-2-checkpoint.md`:

1. Walk through what happens when you call `model.generate(prompt, temperature=0.8)` — what's the model doing under the hood, step by step?
2. What's the difference between a "base model" and an "instruct-tuned model"?
3. Why does temperature affect output diversity?
4. If your model's generations are repetitive, what 3 things could you try?

---

## Honest expectations for Week 2

- nanoGPT on Shakespeare with a small model **will not produce coherent text**. That's fine. The point is the pipeline.
- If you want better outputs, fine-tune a real small model (Qwen3-0.6B, SmolLM2-135M) for your Playground instead — see `app_skeleton.py` for both options.
- Some of the lecture will be confusing on first watch. Re-watch the attention section if needed; it's the core idea.
