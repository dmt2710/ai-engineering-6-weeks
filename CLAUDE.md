# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A 6-week self-directed AI engineering curriculum producing 5 deployed projects. Each week is self-contained: its own `README.md` with daily checkboxes, `requirements.txt`, and skeleton code to build on. The overall shape is:

| Week | Project | Primary stack |
|---|---|---|
| 0 | ML/DL foundations (optional) | PyTorch, micrograd |
| 1 | Tokenization + bigram/MLP models | nanoGPT-style notebooks |
| 2 | LLM Playground (Project 1) | nanoGPT or HF Transformers + Gradio |
| 3 | Customer Support RAG Chatbot (Project 2) | LlamaIndex + ChromaDB + RAGAS + Gradio |
| 4 | Ask-the-Web Agent (Project 3) | smolagents + Tavily + BeautifulSoup + Gradio |
| 5 | Deep Research Agent (Project 4) | LangGraph + LangChain + Tavily + Ollama |
| 6 | Multimodal + Capstone (Project 5) | Diffusers + PEFT + choice of stack |

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# Then install per-week extras:
pip install -r week-X-<name>/requirements.txt
```

Required API keys (use `python-dotenv` with a `.env` file):
- `OPENAI_API_KEY` — used across weeks 3–5 skeletons
- `TAVILY_API_KEY` — weeks 4–5 (free tier at tavily.com)

## Running skeleton apps

Each week's skeleton app launches a Gradio UI:

```bash
# Week 2
python week-2-build-gpt/app_skeleton.py

# Week 3
python week-3-rag-chatbot/rag_skeleton.py  # put docs in week-3-rag-chatbot/data/

# Week 4
python week-4-agents/agent_skeleton.py

# Week 5
python week-5-deep-research/research_skeleton.py
```

For notebooks, launch Jupyter from the repo root and open the relevant `notebooks/` subfolder inside each week directory.

## Architecture patterns across projects

**Project 2 (RAG):** `SimpleDirectoryReader` ingests `./data/` → HuggingFace embeddings (`BAAI/bge-small-en-v1.5`) → ChromaDB persistent store → LlamaIndex `VectorStoreIndex` → Gradio `ChatInterface`. The index is rebuilt only when the Chroma collection is empty; subsequent runs load from disk.

**Project 3 (Agent):** `smolagents.CodeAgent` orchestrates two tools (`web_search` via Tavily, `fetch_url` via requests+BeautifulSoup) with a `LiteLLMModel` backend. `max_steps=6` guards against infinite loops.

**Project 4 (Deep Research):** LangGraph `StateGraph` with four nodes in sequence: `planner` (reasoning model) → `worker` (parallel sub-question research) → `synthesizer` → `critic`. The critic drives a conditional edge back to `planner` if the report is incomplete and `iterations < 2`. State uses `Annotated[list, operator.add]` for findings accumulated from parallel workers.

## Deployment target

All projects ship to Hugging Face Spaces (free). Tag each shipped project:
```bash
git tag -a v1-llm-playground -m "Project 1 shipped"   # weeks 2
git tag -a v2-rag-chatbot -m "Project 2 shipped"       # week 3
git tag -a v3-web-agent -m "Project 3 shipped"         # week 4
git tag -a v4-deep-research -m "Project 4 shipped"     # week 5
git tag -a v5-capstone -m "Capstone shipped"           # week 6
```

## Common debugging notes from the READMEs

- CUDA OOM: reduce `batch_size` or `block_size`
- NaN loss: lower learning rate 10x
- Agent hallucinating tools: lower temperature, sharpen tool docstrings
- Slow embeddings: use `all-MiniLM-L6-v2` (sentence-transformers) instead of larger models; or use OpenAI `text-embedding-3-small`
- Reasoning model too slow locally: use `deepseek-r1:1.5b` via Ollama or `o4-mini` via API
