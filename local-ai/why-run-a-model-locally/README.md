# Why run an AI model on your own computer? Privacy, cost, and offline use

> Companion code for [Why run an AI model on your own computer? Privacy, cost, and offline use](https://analyticsmadesimple.com/tutorials/why-run-a-model-locally/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Talking to a local model from Python

The Python program below connects to a model running on your own computer, checks that it is reachable, and prints the answer as it arrives, without sending anything over the internet.

```python
# Query a Local Model via OpenAI-Compatible Localhost Endpoint
import os
import requests
from openai import OpenAI

# Connect to local runner (e.g. Ollama or LM Studio) bound to localhost
# Notice the base_url points to loopback port 11434 rather than api.openai.com
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="local-no-key-required"
)

def stream_local_response(prompt: str, model_name: str = "qwen3.5:9b"):
    print(f"Connecting to local model: {model_name}...")
    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": "You are a private local forensics assistant. Answer concisely."},
                {"role": "user", "content": prompt}
            ],
            stream=True,
            temperature=0.2
        )

        print("\n--- Streaming Local Response ---\n")
        for chunk in response:
            delta = chunk.choices[0].delta.content
            if delta:
                print(delta, end="", flush=True)
        print("\n\nExecution complete. Zero external network packets sent.")
    except Exception as e:
        print(f"Connection failed: Ensure local server is running on localhost:11434. Error: {e}")

# Example: three made-up invoice lines that never leave your computer
if __name__ == "__main__":
    stream_local_response(
        "Q3 invoice lines: INV-104 $1,200 paid twice on Sep 3; INV-118 $480 paid once; "
        "INV-121 $9,900 with no purchase order. Which lines look unusual, and why?"
    )
```

---

Full explanation: [Why run an AI model on your own computer? Privacy, cost, and offline use](https://analyticsmadesimple.com/tutorials/why-run-a-model-locally/)
