# Where should you run an AI model from Hugging Face?

> Companion code for [Where should you run an AI model from Hugging Face?](https://analyticsmadesimple.com/tutorials/hugging-face-inference-paths-serverless-dedicated-local/) on Analytics Made Simple.

## Files

- [`one_client_three_targets.py`](./one_client_three_targets.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## One client for every option

The [InferenceClient](https://huggingface.co/docs/huggingface_hub/guides/inference) in the `huggingface_hub` library, a package of ready-made Python code, can talk to all of these. You choose the target with one setting, and the rest of your code stays the same.

```python
# one_client_three_targets.py
import os
from huggingface_hub import InferenceClient

TARGET = os.getenv("TARGET", "providers")  # "providers", "endpoint", or "local"
HF_TOKEN = os.getenv("HF_TOKEN")

if TARGET == "endpoint":    # your own Inference Endpoint
    client = InferenceClient(base_url=os.environ["ENDPOINT_URL"], api_key=HF_TOKEN)
elif TARGET == "local":     # a vLLM server on your machine
    client = InferenceClient(base_url="http://localhost:8000/v1", api_key="not-needed")
else:                       # Hugging Face Inference Providers
    client = InferenceClient(api_key=HF_TOKEN)

if TARGET == "providers" and not HF_TOKEN:
    raise SystemExit("Set HF_TOKEN to call Inference Providers. Nothing was sent.")

response = client.chat.completions.create(
    model="google/gemma-4-31B-it",
    messages=[{"role": "user", "content": "Name two reasons to run a model on your own hardware."}],
    max_tokens=120,
)
print(response.choices[0].message.content)
```

Run without a token, it stops before sending anything and prints:

Output shown in the post:

```text
Set HF_TOKEN to call Inference Providers. Nothing was sent.
```

---

Full explanation: [Where should you run an AI model from Hugging Face?](https://analyticsmadesimple.com/tutorials/hugging-face-inference-paths-serverless-dedicated-local/)
