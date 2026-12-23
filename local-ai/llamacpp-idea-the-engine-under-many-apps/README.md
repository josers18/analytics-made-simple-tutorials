# What is llama.cpp, and why do so many local AI apps use it?

> Companion code for [What is llama.cpp, and why do so many local AI apps use it?](https://analyticsmadesimple.com/tutorials/llamacpp-idea-the-engine-under-many-apps/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)
- [`example.py`](./example.py)

## How to run

- `example.py` needs a model server running on your computer.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Running the built-in server

You can build it yourself or download a ready-made version from [the llama.cpp project page](https://github.com/ggml-org/llama.cpp) (checked September 2026). Then you point it at a model file from your terminal, the text window where you type commands:

```bash
# Compile llama.cpp from source with Metal acceleration (macOS)
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
cmake -B build -DGGML_METAL=ON
cmake --build build --config Release -j

# Launch the native production HTTP server
./build/bin/llama-server \
    -m /path/to/models/Qwen3.5-9B-Q4_K_M.gguf \
    -c 8192 \
    -ngl 99 \
    -t 8 \
    --port 8080 \
    --host 127.0.0.1
```

Here is what each setting does:

## Connecting to llama-server from Python

Because llama-server speaks OpenAI's format, any Python program built for OpenAI can use it by changing one address.

```python
import time
from openai import OpenAI

# Connect to native llama-server listening on localhost port 8080
client = OpenAI(
    base_url="http://127.0.0.1:8080/v1",
    api_key="not-required"
)

# Define an enterprise compliance prompt
audit_text = """
Supplier Agreement - Vendor ID 9842
Section 14.3: Customer data may be retained on vendor development servers for up to 90 days
post-contract termination for algorithmic performance validation and internal model tuning.
Section 14.4: Vendor shall notify Customer of confirmed data breaches within 45 business days.
"""

system_prompt = (
    "You are a corporate data governance officer. Analyze the contract text strictly for "
    "compliance violations regarding data retention and breach notification timelines. "
    "Highlight unacceptable risks in concise bullet points."
)

print("Connecting to native llama-server...")
start_time = time.time()
token_count = 0

response_stream = client.chat.completions.create(
    model="default",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Review this text:\n{audit_text}"}
    ],
    temperature=0.1,
    stream=True
)

for chunk in response_stream:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)
        token_count += 1

total_time = time.time() - start_time
speed = token_count / total_time if total_time > 0 else 0
print(f"\n\nPerformance: {token_count} tokens generated in {total_time:.2f}s ({speed:.1f} tokens/sec)")
```

Run this against llama-server on your computer, and answers start quickly. Because the server is one small program, it handles a steady stream of requests without the pauses that heavier setups can have. That is why many teams use it for work that runs on its own.

---

Full explanation: [What is llama.cpp, and why do so many local AI apps use it?](https://analyticsmadesimple.com/tutorials/llamacpp-idea-the-engine-under-many-apps/)
