# 🧠 Concept Cheat Sheet

Quick reference for the most important concepts across the 6 weeks. Use it when a term comes up and you want a 1-sentence refresher.

---

## Tokenization

- **Token**: a unit of text the model sees — usually a subword like "ing" or "▁the".
- **BPE (Byte-Pair Encoding)**: merges frequent character pairs until you reach a target vocab size.
- **Vocab size**: total unique tokens (e.g. GPT-2 has ~50k, modern models 100k-200k).
- **Why subword?** Whole-word is too big; characters are too slow. Subwords are the goldilocks zone.

## Architecture

- **Embedding**: maps token IDs to vectors (e.g. token 42 → 768-dim vector).
- **Attention**: each token "looks at" other tokens and decides which matter for its next prediction.
- **Multi-head attention**: run attention multiple times in parallel with different learned projections.
- **Transformer block**: attention → MLP → residual + layer norm. Stack many of these.
- **Decoder-only**: GPT-style. Predicts next token given previous tokens. What 99% of modern LLMs are.

## Training

- **Pre-training**: teach the model to predict the next token on huge internet text. Output: "base model".
- **SFT (Supervised Fine-Tuning)**: show the model good examples of (prompt, ideal response). Output: "instruct model".
- **RLHF**: train a reward model from human preferences, use it to score the LLM, optimize with PPO.
- **DPO (Direct Preference Optimization)**: skip the reward model, optimize directly on preference pairs. Simpler than RLHF.

## Generation / Sampling

- **Temperature**: controls randomness. 0.0 = deterministic, 1.0 = "default", 2.0 = wild.
- **Top-k**: only sample from the k highest-probability tokens.
- **Top-p (nucleus)**: only sample from the smallest set of tokens whose probabilities sum to p.
- **Beam search**: explore multiple paths in parallel, keep the best. Good for translation, bad for creative.

## Adaptation

- **Fine-tuning**: update all weights. Expensive.
- **LoRA**: add small "adapter" matrices and only train those. ~1% of the params, ~same quality.
- **PEFT**: umbrella term — Parameter-Efficient Fine-Tuning (LoRA, prefix tuning, etc.).
- **Quantization**: store weights in fewer bits (4-bit, 8-bit) to fit big models on small GPUs.

## RAG

- **Embedding**: a vector representation of text where semantically similar texts are close.
- **Vector DB**: stores embeddings and supports fast nearest-neighbor search (Chroma, Qdrant, Pinecone).
- **Chunking**: splitting docs into smaller pieces before embedding. Chunk size matters a lot.
- **Retrieval**: given a query, find the top-k most similar chunks.
- **Re-ranking**: a second model re-orders retrieved chunks for better quality.
- **Sentence-window retrieval**: retrieve a sentence, expand to its surrounding window for context.
- **Auto-merging retrieval**: retrieve small chunks; if many siblings hit, return the parent chunk.

## RAG Evaluation (RAGAS metrics)

- **Context Precision**: of the retrieved chunks, how many are actually relevant?
- **Context Recall**: of all relevant info, how much did we retrieve?
- **Faithfulness**: does the answer stick to the retrieved context (vs hallucinate)?
- **Answer Relevancy**: does the answer actually address the question?

## Agents

- **Agent**: an LLM that decides what tools to call in a loop, with no fixed control flow.
- **Workflow**: a fixed sequence of LLM calls. Not an agent.
- **Tool calling**: the LLM outputs a structured request (function name + args) that your code executes.
- **ReAct**: pattern alternating Thought → Action → Observation → Thought...
- **Reflexion**: agent reflects on past failures and tries again.
- **MCP (Model Context Protocol)**: a standard for connecting tools/data to LLMs. One protocol, many integrations.
- **A2A**: agent-to-agent communication patterns.

## Agent patterns (from Anthropic's "Building Effective Agents")

- **Prompt chaining**: one LLM call's output → next LLM call's input.
- **Routing**: classifier picks which specialized prompt/model to use.
- **Parallelization**: fan out subtasks, fan in results.
- **Orchestrator-workers**: lead agent assigns work to specialist sub-agents.
- **Evaluator-optimizer**: one LLM generates, another critiques, loop until good.

## Reasoning models

- **CoT (Chain-of-Thought)**: prompt the model to "think step by step" before answering.
- **ToT (Tree-of-Thoughts)**: explore multiple reasoning branches, evaluate, pick best.
- **Self-refinement**: generate → critique → revise loop.
- **Inference-time scaling**: spending more compute at inference (more thinking) → better answers.
- **STaR**: train on the model's own correct reasoning traces.
- **PRM (Process Reward Model)**: rewards each step of reasoning, not just the final answer.

## Diffusion

- **Forward process**: gradually add noise to an image until it's pure noise.
- **Reverse process**: train a model to remove noise step by step → generates new images.
- **U-Net**: the standard noise-prediction architecture for diffusion (CNN-based).
- **DiT**: U-Net replaced with a Transformer. What modern video models use.
- **Latent diffusion**: diffuse in a compressed (latent) space, not pixel space. Way more efficient. Stable Diffusion uses this.
- **CLIP**: a model that scores how well an image matches a text caption.

## Evaluation metrics

- **Perplexity**: language model's uncertainty. Lower = better at predicting next token.
- **FID**: image quality metric — distance between generated and real image distributions. Lower = better.
- **IS (Inception Score)**: image quality + diversity. Higher = better.
- **CLIP score**: how well a generated image matches its prompt. Higher = better.
- **BLEU / ROUGE**: text overlap metrics (translation, summarization). Higher = better.
- **Win rate**: % of times a model is preferred over a baseline in human/LLM judging.
