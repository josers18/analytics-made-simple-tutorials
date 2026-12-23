# What are Hugging Face Spaces? Try and share AI demos without code

> Companion code for [What are Hugging Face Spaces? Try and share AI demos without code](https://analyticsmadesimple.com/tutorials/hugging-face-spaces-try-share-ai-demos-without-code/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`app.py`](./app.py)

## How to run

- `example_1.py` needs the `spaces` library.
- `app.py` needs the `gradio` library.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## ZeroGPU: a GPU only while it works

To use it, choose ZeroGPU in the Space’s hardware settings, import the `spaces` library, and mark the function that needs a GPU:

```python
import spaces
from transformers import pipeline

# Loads at startup on the CPU
pipe = pipeline("text-generation", model="Qwen/Qwen3.5-0.8B")


@spaces.GPU(duration=60)  # borrow a GPU from the shared pool for up to 60 seconds
def generate(prompt):
    return pipe(prompt, max_new_tokens=256)[0]["generated_text"]
```

In plain words, the model loads once when the Space starts. Each time someone calls `generate`, the decorator borrows a GPU for up to 60 seconds, runs the model, and returns the text.

## Build a simple chat demo

A working Space needs two files: `requirements.txt`, listing the libraries (here, `gradio` and `huggingface_hub`), and `app.py`. The app below uses Gradio’s [ChatInterface](https://www.gradio.app/guides/creating-a-chatbot-fast), which handles the chat window, history, and streaming for you.

```python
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
```

In plain words, `reply` builds the conversation from the system prompt, earlier turns, and the new message. It sends that to the model through Hugging Face’s hosted inference (running a trained model to get answers) and yields the answer piece by piece, so it appears as it is written. The two extra inputs let testers change the system prompt, the standing instructions the model follows, and the temperature, how varied the answers are. Add a secret named `HF_TOKEN` in the Space’s settings, or the model call will fail. On October 5, 2026, Hugging Face listed [Gemma 4 31B](https://huggingface.co/google/gemma-4-31B-it) as live with three hosted providers, and it answered our test request directly, without a long hidden thinking step.

---

Full explanation: [What are Hugging Face Spaces? Try and share AI demos without code](https://analyticsmadesimple.com/tutorials/hugging-face-spaces-try-share-ai-demos-without-code/)
