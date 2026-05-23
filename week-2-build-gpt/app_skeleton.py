"""
Project 1 — LLM Playground (skeleton)

Two paths:
  1) Use your trained nanoGPT (educational, small, gibberish output)
  2) Use a real small open model from HF (recommended for shipping)

Pick whichever motivates you. Both teach the same shipping skills.
"""

import gradio as gr
import torch

# ---------- Option A: Your trained nanoGPT ----------
# from nanogpt_model import NanoGPT, decode, encode  # your code from notebooks/

# def load_nanogpt():
#     model = NanoGPT(...)
#     model.load_state_dict(torch.load("nanogpt_weights.pt"))
#     model.eval()
#     return model


# ---------- Option B: Small open instruct model (recommended) ----------
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_NAME = "Qwen/Qwen3-0.6B"  # or "HuggingFaceTB/SmolLM2-135M-Instruct"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
model.eval()


def generate(prompt: str, temperature: float, top_k: int, top_p: float,
             max_new_tokens: int, seed: int):
    if seed > 0:
        torch.manual_seed(seed)

    inputs = tokenizer(prompt, return_tensors="pt")
    with torch.no_grad():
        out = model.generate(
            **inputs,
            do_sample=True,
            temperature=max(temperature, 1e-5),
            top_k=int(top_k) if top_k > 0 else None,
            top_p=top_p,
            max_new_tokens=int(max_new_tokens),
            pad_token_id=tokenizer.eos_token_id,
        )
    return tokenizer.decode(out[0], skip_special_tokens=True)


with gr.Blocks(title="LLM Playground") as demo:
    gr.Markdown("# 🎛️ LLM Playground")
    gr.Markdown(f"Model: `{MODEL_NAME}`")

    with gr.Row():
        with gr.Column():
            prompt = gr.Textbox(label="Prompt", lines=4,
                                value="Once upon a time in a faraway kingdom,")
            temperature = gr.Slider(0.0, 2.0, value=0.8, label="Temperature")
            top_k = gr.Slider(0, 200, value=50, step=1, label="Top-k (0 = off)")
            top_p = gr.Slider(0.0, 1.0, value=0.95, label="Top-p")
            max_new = gr.Slider(10, 500, value=100, step=10, label="Max new tokens")
            seed = gr.Slider(0, 9999, value=0, step=1, label="Seed (0 = random)")
            btn = gr.Button("Generate", variant="primary")
        with gr.Column():
            output = gr.Textbox(label="Output", lines=15)

    btn.click(generate,
              inputs=[prompt, temperature, top_k, top_p, max_new, seed],
              outputs=output)

if __name__ == "__main__":
    demo.launch()
