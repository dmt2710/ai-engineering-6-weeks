"""
Project 4 — Deep Research Agent (skeleton)

A LangGraph workflow: planner -> parallel sub-agents -> synthesizer -> critic.

Required env vars:
  OPENAI_API_KEY  (or swap for Anthropic / Ollama)
  TAVILY_API_KEY
"""

from typing import TypedDict, Annotated
import operator
import os

from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from tavily import TavilyClient

tavily = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

# Use a reasoning model for the planner if you have access; o4-mini works well.
planner_llm = ChatOpenAI(model="o4-mini")
worker_llm = ChatOpenAI(model="gpt-4o-mini")
writer_llm = ChatOpenAI(model="gpt-4o-mini")


class State(TypedDict):
    question: str
    sub_questions: list[str]
    findings: Annotated[list[str], operator.add]  # appended by parallel workers
    report: str
    iterations: int


def planner_node(state: State) -> State:
    """Decompose the question into 3-5 sub-questions."""
    sys = SystemMessage(content=(
        "You are a research planner. Given a complex question, decompose it "
        "into 3-5 focused sub-questions that, answered together, fully address "
        "the original. Return ONLY the sub-questions, one per line, no numbering."
    ))
    msg = HumanMessage(content=state["question"])
    resp = planner_llm.invoke([sys, msg])
    subs = [s.strip("- ").strip() for s in resp.content.split("\n") if s.strip()]
    return {"sub_questions": subs[:5], "iterations": state.get("iterations", 0) + 1}


def worker_node(state: State) -> State:
    """For each sub-question: search, read, summarize. Runs sequentially here;
    you can parallelize with LangGraph's Send API for stretch goals."""
    findings = []
    for q in state["sub_questions"]:
        search = tavily.search(query=q, max_results=3, include_answer=True)
        context = "\n\n".join(
            f"[{r['url']}]\n{r['content']}" for r in search["results"]
        )
        sys = SystemMessage(content=(
            "Answer the sub-question using ONLY the provided sources. "
            "Cite URLs inline. If sources conflict, note it."
        ))
        msg = HumanMessage(content=f"Sub-question: {q}\n\nSources:\n{context}")
        resp = worker_llm.invoke([sys, msg])
        findings.append(f"### {q}\n\n{resp.content}")
    return {"findings": findings}


def synthesizer_node(state: State) -> State:
    """Combine sub-question findings into a unified report."""
    sys = SystemMessage(content=(
        "You are a research writer. Combine the sub-question findings into a "
        "single coherent report answering the original question. Preserve "
        "citations as inline URLs. Use markdown headings."
    ))
    msg = HumanMessage(content=(
        f"Original question: {state['question']}\n\n"
        f"Findings:\n\n" + "\n\n".join(state["findings"])
    ))
    resp = writer_llm.invoke([sys, msg])
    return {"report": resp.content}


def critic_node(state: State) -> State:
    """Decide whether report is complete or needs another loop."""
    sys = SystemMessage(content=(
        "You are a critical reviewer. Given a question and a draft report, "
        "respond with exactly 'COMPLETE' if the report fully answers the "
        "question, or 'INCOMPLETE: <reason>' if it doesn't. Be strict."
    ))
    msg = HumanMessage(content=(
        f"Question: {state['question']}\n\nReport:\n{state['report']}"
    ))
    resp = writer_llm.invoke([sys, msg])
    if "COMPLETE" in resp.content and "INCOMPLETE" not in resp.content:
        return state  # done
    # If not complete and we've looped < 2x, send back to planner with feedback
    if state["iterations"] < 2:
        return {"question": state["question"] + f"\n[Reviewer note: {resp.content}]"}
    return state  # give up after 2 iterations


def should_continue(state: State):
    if "INCOMPLETE" in state.get("report", "") and state["iterations"] < 2:
        return "planner"
    return END


# Build graph
graph = StateGraph(State)
graph.add_node("planner", planner_node)
graph.add_node("worker", worker_node)
graph.add_node("synthesizer", synthesizer_node)
graph.add_node("critic", critic_node)

graph.set_entry_point("planner")
graph.add_edge("planner", "worker")
graph.add_edge("worker", "synthesizer")
graph.add_edge("synthesizer", "critic")
graph.add_conditional_edges("critic", should_continue, {"planner": "planner", END: END})

app = graph.compile()


if __name__ == "__main__":
    question = "What are the main differences between RAG and fine-tuning in 2026, and when should I pick which?"
    result = app.invoke({"question": question, "iterations": 0, "findings": []})
    print(result["report"])
