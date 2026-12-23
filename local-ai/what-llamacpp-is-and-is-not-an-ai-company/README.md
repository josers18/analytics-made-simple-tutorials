# What is llama.cpp? A free program that runs AI models on your computer

> Companion code for [What is llama.cpp? A free program that runs AI models on your computer](https://analyticsmadesimple.com/tutorials/what-llamacpp-is-and-is-not-an-ai-company/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)
- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Why it avoids extra software

llama.cpp skips all of that. It's written in plain C and C++, the same languages most operating systems are built in. It doesn't need Python. It doesn't need extra math libraries unless you choose to add them yourself. Point it at a bare computer with nothing but a standard compiler installed, and it builds into one small program in under thirty seconds:

```bash
# Clone the clean source repository
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp

# Configure build with CMake (zero third-party libraries needed)
cmake -B build

# Compile the native high-performance binary
cmake --build build --config Release -j
```

What you get is one file, called llama-cli, that talks directly to your operating system and processor. It reads the model's saved weights from a single-file format (GGUF, a common way to package a model so it runs on ordinary computers), lines the numbers up in memory itself, and runs the math close to the chip's top speed.

## Try it yourself: a quick test

Here's a plain example. This short Python script talks to a llama.cpp server running on your own machine. Instead of going through a cloud vendor's software kit, it connects straight to llama.cpp's built-in web server and measures how fast it responds:

```python
import time
import requests
import json

# Configuration for native llama.cpp HTTP server daemon
LLAMA_SERVER_URL = "http://127.0.0.1:8080/completion"

def query_native_llamacpp(prompt: str, max_tokens: int = 150):
    payload = {
        "prompt": prompt,
        "n_predict": max_tokens,
        "temperature": 0.2,
        "top_p": 0.95,
        "stop": ["\n\n", "User:", "###"]
    }

    print(f"--- Sending Inference Request to Native llama.cpp ---\nPrompt: {prompt}\n")
    start_time = time.time()

    try:
        response = requests.post(
            LLAMA_SERVER_URL,
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=30
        )
        response.raise_for_status()
        data = response.json()

        elapsed = time.time() - start_time
        content = data.get("content", "").strip()
        tokens_evaluated = data.get("tokens_evaluated", 0)
        tokens_predicted = data.get("tokens_predicted", 0)

        # Calculate exact hardware metrics
        gen_speed = tokens_predicted / elapsed if elapsed > 0 else 0

        print(f"Generated Output:\n{content}\n")
        print("--- Telemetry Summary ---")
        print(f"Prompt Tokens: {tokens_evaluated}")
        print(f"Generated Tokens: {tokens_predicted}")
        print(f"Total Duration: {elapsed:.2f} seconds")
        print(f"Generation Speed: {gen_speed:.1f} tokens/second")

    except requests.exceptions.ConnectionError:
        print("Error: llama-server is not running on localhost:8080.")
        print("Launch it using: ./build/bin/llama-server -m <model.gguf> -c 2048")

if __name__ == "__main__":
    sample_prompt = "Explain why zero-dependency C++ software provides higher reliability than Python runtimes:"
    query_native_llamacpp(sample_prompt)
```

That's the whole point of the design. The server answering these requests isn't a Python program running through a typical web framework. It's a single compiled program that handles the web request itself, reads the incoming data directly in memory, and streams back each word with almost no extra overhead.

---

Full explanation: [What is llama.cpp? A free program that runs AI models on your computer](https://analyticsmadesimple.com/tutorials/what-llamacpp-is-and-is-not-an-ai-company/)
