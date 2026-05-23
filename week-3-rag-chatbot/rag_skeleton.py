"""
Project 2 — RAG Chatbot (skeleton)

Minimal LlamaIndex + Chroma + Gradio. Customize the data loader for your docs.
"""

import os
import gradio as gr
import chromadb
from llama_index.core import (
    VectorStoreIndex,
    SimpleDirectoryReader,
    StorageContext,
    Settings,
)
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.openai import OpenAI  # or swap for Anthropic / Ollama

# ----- Config -----
DATA_DIR = "./data"               # put your docs here
PERSIST_DIR = "./chroma_store"
EMBED_MODEL = "BAAI/bge-small-en-v1.5"

# ----- Models -----
Settings.embed_model = HuggingFaceEmbedding(model_name=EMBED_MODEL)
Settings.llm = OpenAI(model="gpt-4o-mini")  # cheap + fast


def build_index():
    """Build or load the Chroma-backed index."""
    db = chromadb.PersistentClient(path=PERSIST_DIR)
    coll = db.get_or_create_collection("docs")
    vstore = ChromaVectorStore(chroma_collection=coll)
    storage = StorageContext.from_defaults(vector_store=vstore)

    if coll.count() == 0:
        print("Ingesting documents...")
        docs = SimpleDirectoryReader(DATA_DIR).load_data()
        index = VectorStoreIndex.from_documents(docs, storage_context=storage)
    else:
        print("Loading existing index...")
        index = VectorStoreIndex.from_vector_store(vstore)
    return index


index = build_index()
query_engine = index.as_query_engine(similarity_top_k=4)


SYSTEM_PROMPT = """You are a helpful documentation assistant. Answer ONLY from
the provided context. If the context doesn't contain the answer, say "I don't
know based on the provided docs." Always cite source filenames."""


def chat(message, history):
    response = query_engine.query(message)
    answer = str(response)
    sources = "\n\n**Sources:**\n" + "\n".join(
        f"- {n.metadata.get('file_name', 'unknown')}"
        for n in response.source_nodes
    )
    return answer + sources


demo = gr.ChatInterface(
    fn=chat,
    title="📚 Docs RAG Chatbot",
    description="Ask questions about the docs in ./data",
    examples=["What is this project about?", "How do I install it?"],
)

if __name__ == "__main__":
    demo.launch()
