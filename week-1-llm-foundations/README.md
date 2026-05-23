# Week 1 — LLM Foundations + Tokenization

**Project 1 (Part A):** Build foundational understanding. You'll ship the full LLM Playground next week.

**Time:** 5-6 hours.

---

## Goals

By end of week, you can:
- Explain what a language model does in 2 sentences
- Explain BPE tokenization in 3 sentences
- Train a character-level bigram model on text you choose

---

## Daily checkboxes

### Day 1.1 — Intro to language modeling (1.5h)
- [ ] Karpathy lecture 2: "The spelled-out intro to language modeling: building makemore"
  - https://www.youtube.com/watch?v=PaCmpygFfXo
- [ ] Code along in `notebooks/makemore_bigram.ipynb`
- [ ] **Commit** notebook with a working bigram model

### Day 1.2 — MLP-based language model (1h)
- [ ] Karpathy lecture 3: "Building makemore Part 2: MLP"
  - https://www.youtube.com/watch?v=TCH_1BHY58I
- [ ] Code along in `notebooks/makemore_mlp.ipynb`
- [ ] **Commit** notebook

### Day 1.3 — Tokenization deep dive (1h)
- [ ] Karpathy: "Let's build the GPT Tokenizer" — watch first half (~1hr)
  - https://www.youtube.com/watch?v=zduSFxRajkE
- [ ] Write 5 sentences in `notes/bpe_explained.md`: what is BPE and why do LLMs need it?

### Day 1.4 — Big-picture context (0.5h)
- [ ] Read Stanford CS336 Lecture 1 slides — skim, don't deep-dive
  - https://stanford-cs336.github.io/spring2025/
- [ ] Add 3 things that surprised you to `journal/week-1.md`

### Day 1.5 — STRETCH (1h, optional)
- [ ] Read the FineWeb blog post on Hugging Face
  - https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1
- [ ] One paragraph in `notes/data_filtering.md`: why is pretraining data filtering hard?

---

## Weekend mini-project

Train a character-level bigram model on a text file **you choose**:
- Your favorite book (Project Gutenberg has free text)
- Song lyrics from one artist
- A codebase you like (Python source files concatenated)

Push to GitHub with a README showing:
- What text you trained on
- A loss curve
- 5 sample generations

Tag: `git tag -a w1-checkpoint -m "Bigram model trained"`

---

## Self-check

Answer in `journal/week-1-checkpoint.md`:

1. Why do we need tokenization at all?
2. What's the difference between character-level and BPE tokenization? When would you prefer each?
3. What is a "context length" and what limits it?
4. What is a "loss function" for a language model — what is it actually measuring?

---

## Stuck? Common gotchas

- **CUDA out of memory:** Reduce `batch_size` or `block_size`.
- **Loss is NaN:** Lower the learning rate by 10x.
- **Generations are gibberish:** That's expected for tiny models. Train longer or accept it.
- **Slow training:** Use Colab/Kaggle free GPU instead of CPU.
