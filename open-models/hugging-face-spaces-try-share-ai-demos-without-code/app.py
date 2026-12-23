# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What are Hugging Face Spaces? Try and share AI demos without code (https://analyticsmadesimple.com/tutorials/hugging-face-spaces-try-share-ai-demos-without-code/)
# License: MIT

# app.py
import os
import gradio as gr
from huggingface_hub import InferenceClient

# Read the token from the Space's Secrets, never from the code
client = InferenceClient(api_key=os.getenv("HF_TOKEN"))
MODEL = "google/gemma-4-31B-it"


def text_of(content):
    # Gradio may store a message as plain text or as a list of parts
    if isinstance(content, str):
        return content
    return " ".join(p.get("text", "") for p in content if isinstance(p, dict))


def reply(message, history, system_prompt, temperature):
    messages = [{"role": "system", "content": system_prompt}]
    for turn in history:  # earlier turns, as {"role": ..., "content": ...}
        messages.append({"role": turn["role"], "content": text_of(turn["content"])})
    messages.append({"role": "user", "content": message})

    answer = ""
    for chunk in client.chat.completions.create(
        model=MODEL, messages=messages, max_tokens=512,
        temperature=temperature, stream=True,
    ):
        if chunk.choices:
            answer += chunk.choices[0].delta.content or ""
            yield answer  # show the answer as it arrives


demo = gr.ChatInterface(
    reply,
    title="Team AI playground",
    additional_inputs=[
        gr.Textbox(value="You are a clear, concise assistant.", label="System prompt"),
        gr.Slider(0.0, 1.0, value=0.2, step=0.05, label="Temperature"),
    ],
)

if __name__ == "__main__":
    demo.launch()
