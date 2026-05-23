# Week 0 — ML/DL Foundations (Optional but Recommended)

**Skip if:** You've trained a neural net before and know what backprop does.
**Don't skip if:** You're new to ML. Going straight into Week 1 without this will hurt.

**Time:** ~6 hours, ideally a weekend.

---

## Goals

By end of week, you can:
- Explain what a gradient is in 1 sentence
- Explain what backpropagation does in 1 sentence
- Define a basic neural network in PyTorch and train it on a toy dataset

---

## Daily checkboxes

### Day 0.1 — Visual intuition (2h)
- [ ] Watch 3Blue1Brown "Neural Networks" series, episodes 1–4
  - https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi
- [ ] Write 3 sentences in `journal/week-0.md`: what's a neuron, what's a layer, what's a loss function?

### Day 0.2 — PyTorch hands-on (2h)
- [ ] PyTorch 60-min blitz: https://pytorch.org/tutorials/beginner/deep_learning_60min_blitz.html
- [ ] Code along — don't just read
- [ ] Commit: `notebooks/pytorch_blitz.ipynb`

### Day 0.3 — Build a tiny neural net from scratch (2h)
- [ ] Karpathy lecture 1: "The spelled-out intro to neural networks and backpropagation: building micrograd"
  - https://www.youtube.com/watch?v=VMj-3S1tku0
- [ ] Code along in `notebooks/micrograd.ipynb`
- [ ] Stop when you've reproduced the basic Value class with backprop working

---

## Self-check before moving on

Answer these in `journal/week-0-checkpoint.md`. Try without looking things up first.

1. What is a gradient, in plain English?
2. What does backpropagation actually compute?
3. Why do we need a non-linear activation function?
4. What does `loss.backward()` do in PyTorch?

If you can answer 3 of 4, you're ready for Week 1.

---

## Resources for stuck moments

- **Math anxiety?** Khan Academy's Multivariable Calculus, first 2 modules cover what you need.
- **Python rusty?** Real Python's "Python Basics" course.
- **PyTorch error you can't decipher?** Paste into an LLM with the prompt: "Explain this PyTorch error to someone new to ML and suggest 3 likely causes."
