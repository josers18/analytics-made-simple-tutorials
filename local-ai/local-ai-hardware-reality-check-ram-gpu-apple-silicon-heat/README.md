# What hardware do you need to run AI on your own computer?

> Companion code for [What hardware do you need to run AI on your own computer?](https://analyticsmadesimple.com/tutorials/local-ai-hardware-reality-check-ram-gpu-apple-silicon-heat/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs a model server running on your computer.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Measuring your own speed in Python

The Python program below times a local model, recording words per second (measured in tokens, small chunks of about three-quarters of a word) and how long the answer takes to start.

```python
# Benchmark Local Model Token Generation Throughput
import time
import requests
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="local-benchmark"
)

def benchmark_hardware_speed(model_name: str = "qwen3.5:9b"):
    test_prompt = (
        "Explain the physical principles of magnetic levitation in high-speed trains. "
        "Provide a detailed, technical three-paragraph explanation."
    )

    print(f"Starting hardware benchmark on model: {model_name}")
    start_time = time.perf_counter()
    first_token_time = None
    token_count = 0

    response = client.chat.completions.create(
        model=model_name,
        messages=[{"role": "user", "content": test_prompt}],
        stream=True,
        temperature=0.1
    )

    for chunk in response:
        delta = chunk.choices[0].delta.content
        if delta:
            if first_token_time is None:
                first_token_time = time.perf_counter()
            token_count += 1
            print(delta, end="", flush=True)

    total_time = time.perf_counter() - start_time
    gen_time = time.perf_counter() - first_token_time if first_token_time else total_time
    ttft = first_token_time - start_time if first_token_time else 0.0
    tokens_per_sec = token_count / gen_time if gen_time > 0 else 0.0

    print("\n\n--- Hardware Benchmark Results ---")
    print(f"Model Evaluated:        {model_name}")
    print(f"Total Tokens Emitted:   {token_count}")
    print(f"Time to First Token:    {ttft:.3f} seconds")
    print(f"Generation Velocity:    {tokens_per_sec:.2f} tokens/second")
    print(f"Total Elapsed Time:     {total_time:.3f} seconds")

# Run the benchmark
if __name__ == "__main__":
    benchmark_hardware_speed("qwen3.5:9b")
```

---

Full explanation: [What hardware do you need to run AI on your own computer?](https://analyticsmadesimple.com/tutorials/local-ai-hardware-reality-check-ram-gpu-apple-silicon-heat/)
