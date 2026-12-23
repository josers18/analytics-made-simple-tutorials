# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to run your first AI model with llama.cpp (https://analyticsmadesimple.com/tutorials/loading-a-gguf-model-and-first-reply/)
# License: MIT

import json
import urllib.request

# llama-server must already be running:
#   llama-server -m ~/models/Qwen3.5-9B-Q4_K_M.gguf -ngl 99 -rea off --port 8080
URL = "http://127.0.0.1:8080/v1/chat/completions"

def ask(prompt: str, max_tokens: int = 200) -> str:
    body = json.dumps({
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": 0.2,
    }).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        reply = json.load(resp)
    speed = reply["timings"]["predicted_per_second"]
    print(reply["choices"][0]["message"]["content"])
    print(f"\n[{speed:.1f} tokens a second]")
    return reply["choices"][0]["message"]["content"]

ask("Summarize the main trade-off between 4-bit and 8-bit quantization in two short bullet points.")
