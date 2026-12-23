# How to run AI on your own computer with Ollama in one command

> Companion code for [How to run AI on your own computer with Ollama in one command](https://analyticsmadesimple.com/tutorials/easiest-path-ollama-one-command-local-ai/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A Python example

The Python program below sends a question to Ollama on your computer and prints the answer as it arrives, along with a few speed numbers.

```python
# Programmatic Query to Ollama Native REST Endpoint
import json
import requests

OLLAMA_HOST = "http://localhost:11434"

def query_ollama_native(prompt: str, model: str = "qwen3.5:9b"):
    url = f"{OLLAMA_HOST}/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": True,
        "options": {
            "temperature": 0.2,
            "num_ctx": 8192
        }
    }

    print(f"Connecting to local Ollama daemon on {url} (Model: {model})...\n")
    try:
        response = requests.post(url, json=payload, stream=True)
        response.raise_for_status()

        for line in response.iter_lines():
            if line:
                chunk = json.loads(line.decode("utf-8"))
                print(chunk.get("response", ""), end="", flush=True)

                # Print execution metrics on completion
                if chunk.get("done", False):
                    total_dur = chunk.get("total_duration", 0) / 1e9
                    eval_count = chunk.get("eval_count", 0)
                    eval_dur = chunk.get("eval_duration", 0) / 1e9
                    speed = eval_count / eval_dur if eval_dur > 0 else 0.0
                    print(f"\n\n--- Ollama Generation Metrics ---")
                    print(f"Total Duration:     {total_dur:.2f} seconds")
                    print(f"Tokens Generated:   {eval_count} tokens")
                    print(f"Evaluation Speed:   {speed:.2f} tokens/second")
    except requests.exceptions.ConnectionError:
        print("Error: Ollama daemon is not running. Start it with 'ollama serve'.")

# Example invocation
if __name__ == "__main__":
    query_ollama_native("Write a Python function to validate credit card Luhn checksums.")
```

---

Full explanation: [How to run AI on your own computer with Ollama in one command](https://analyticsmadesimple.com/tutorials/easiest-path-ollama-one-command-local-ai/)
