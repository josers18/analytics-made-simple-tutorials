# How to run your first AI model with llama.cpp

> Companion code for [How to run your first AI model with llama.cpp](https://analyticsmadesimple.com/tutorials/loading-a-gguf-model-and-first-reply/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)
- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Where to find your first GGUF file

You can download it directly with a standard command-line tool. Let's keep our models in one tidy folder:

```bash
# Create structured models directory
mkdir -p ~/models
cd ~/models

# Download Qwen3.5 9B, compressed at Q4_K_M (about 5.7 GB)
curl -L -O "https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/resolve/main/Qwen3.5-9B-Q4_K_M.gguf"

# Check the file arrived in full
ls -lh Qwen3.5-9B-Q4_K_M.gguf
```

Notice the -L flag in that command. Hugging Face's servers redirect large downloads through a different address. Without -L, the download tool grabs a tiny, useless redirect page instead of the actual model file.

## Running it from a script

To use the model from a program, start llama.cpp’s built-in server once and send it requests. The server comes with llama.cpp, and the Python script below uses only Python’s own built-in tools, so there is nothing extra to install.

```python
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
```

With the server running, the script printed:

Output shown in the post:

```text
*   **4-bit quantization** significantly reduces model size and accelerates inference by using less memory and computational power, but it risks degrading model accuracy due to increased information loss.
*   **8-bit quantization** offers a more balanced compromise, maintaining higher accuracy and stability while still providing moderate efficiency gains over full-precision models.

[62.2 tokens a second]
```

---

Full explanation: [How to run your first AI model with llama.cpp](https://analyticsmadesimple.com/tutorials/loading-a-gguf-model-and-first-reply/)
