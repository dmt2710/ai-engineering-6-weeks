"""
Project 3 — Ask-the-Web Agent (skeleton)

Minimal Perplexity-style agent: question -> search -> fetch -> synthesize.
Uses smolagents + Tavily search. Replace with your stack of choice.

Required env vars:
  TAVILY_API_KEY  (free at https://tavily.com)
  OPENAI_API_KEY  (or swap for Anthropic / local model)
"""

import os
import gradio as gr
from smolagents import CodeAgent, LiteLLMModel, tool
from tavily import TavilyClient

tavily = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])


@tool
def web_search(query: str) -> str:
    """Search the web and return top results.

    Args:
        query: The search query string.
    """
    resp = tavily.search(query=query, max_results=5, include_answer=False)
    out = []
    for i, r in enumerate(resp["results"], 1):
        out.append(f"[{i}] {r['title']}\nURL: {r['url']}\n{r['content']}\n")
    return "\n".join(out)


@tool
def fetch_url(url: str) -> str:
    """Fetch the readable content of a URL.

    Args:
        url: The full URL to fetch.
    """
    import requests
    from bs4 import BeautifulSoup
    try:
        r = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(r.text, "html.parser")
        for s in soup(["script", "style", "nav", "footer"]):
            s.decompose()
        return soup.get_text(separator="\n", strip=True)[:5000]
    except Exception as e:
        return f"Error fetching {url}: {e}"


model = LiteLLMModel(model_id="gpt-4o-mini")

agent = CodeAgent(
    tools=[web_search, fetch_url],
    model=model,
    max_steps=6,
)


SYSTEM = """You are a research assistant. For any user question:
1. Search the web with web_search().
2. Fetch the most relevant URLs with fetch_url().
3. Synthesize a clear, accurate answer with inline citations like [1], [2].
4. End with a 'Sources:' section listing URLs.
If sources contradict, say so. Never fabricate sources."""


def ask(question, history):
    full_query = f"{SYSTEM}\n\nUser question: {question}"
    return agent.run(full_query)


demo = gr.ChatInterface(
    fn=ask,
    title="🔍 Ask-the-Web Agent",
    description="Ask anything. I'll search, read, and cite.",
    examples=[
        "What were the biggest AI papers in Q1 2026?",
        "Compare smolagents vs LangGraph as of today.",
    ],
)

if __name__ == "__main__":
    demo.launch()
