# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is llama.cpp? A free program that runs AI models on your computer (https://analyticsmadesimple.com/tutorials/what-llamacpp-is-and-is-not-an-ai-company/)
# License: MIT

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
