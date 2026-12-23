# Why your team should standardize on one open AI model, like Qwen or Llama

> Companion code for [Why your team should standardize on one open AI model, like Qwen or Llama](https://analyticsmadesimple.com/tutorials/picking-one-default-open-model-stack/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Calling your standard setup from Python

The Python program below connects to a private vLLM server, shows the answer as it arrives, and times how long it takes.

```python
# Query Standardized On-Premise vLLM Inference Server
import time
from openai import OpenAI

def query_standardized_stack(prompt: str, model_tag: str = "Qwen/Qwen3.8-27B"):
    print(f"Connecting to internal serving gateway hosting {model_tag}...")

    # Initialize standard client pointing to private vLLM or LiteLLM gateway
    client = OpenAI(
        base_url="http://internal-vllm-cluster.local:8000/v1",
        api_key="internal-cluster-token"
    )

    system_instruction = (
        "You are an enterprise document intelligence assistant. "
        "Analyze the provided contract clause and output strict JSON extraction."
    )

    start_request = time.time()
    response_stream = client.chat.completions.create(
        model=model_tag,
        messages=[
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=512,
        stream=True  # Low-latency streaming token delivery
    )

    print("Streaming model output:")
    full_response = []
    first_token_time = None

    for chunk in response_stream:
        if chunk.choices and chunk.choices[0].delta.content:
            if first_token_time is None:
                first_token_time = time.time() - start_request
            token = chunk.choices[0].delta.content
            full_response.append(token)
            print(token, end="", flush=True)

    total_time = time.time() - start_request
    print(f"\n\nPerformance Metrics:")
    print(f"  Time to First Token (TTFT): {first_token_time:.3f} seconds")
    print(f"  Total Generation Time: {total_time:.3f} seconds")

# Example execution
test_clause = "The supplier shall deliver payment clearing logs within 2 business hours of reconciliation."
if __name__ == "__main__":
    query_standardized_stack(test_clause)
```

---

Full explanation: [Why your team should standardize on one open AI model, like Qwen or Llama](https://analyticsmadesimple.com/tutorials/picking-one-default-open-model-stack/)
