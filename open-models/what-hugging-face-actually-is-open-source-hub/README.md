# What is Hugging Face, and why is it not just another chatbot?

> Companion code for [What is Hugging Face, and why is it not just another chatbot?](https://analyticsmadesimple.com/tutorials/what-hugging-face-actually-is-open-source-hub/) on Analytics Made Simple.

## Files

- [`hub_inspection.py`](./hub_inspection.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Hands-on: inspecting and calling the Hub in Python

Below is a short script that connects to the Hub, checks a model's details without downloading its huge files, and sends one quick test question to an open model.

```python
# hub_inspection.py
import os
from huggingface_hub import HfApi, InferenceClient

# Optional free Hugging Face User Access Token (from huggingface.co/settings/tokens)
HF_TOKEN = os.getenv("HF_TOKEN")

api = HfApi(token=HF_TOKEN)

# 1. Inspect model repository metadata without downloading multi-gigabyte weights
model_id = "google/gemma-4-31B-it"
info = api.model_info(model_id)

print("=" * 60)
print(f"Repository: {info.id}")
print(f"Author:     {info.author}")
print(f"Downloads:  {info.downloads:,} in the last 30 days")
print(f"Likes:      {info.likes:,}")
print(f"Pipeline:   {info.pipeline_tag}")
print(f"Tags:       {info.tags[:5]}")
print("=" * 60)

# 2. Optional: send one test question through Hugging Face's hosted inference.
# This needs a token; without one, the script stops here.
if not HF_TOKEN:
    print("Set HF_TOKEN to also send a test question. Metadata check done.")
else:
    client = InferenceClient(api_key=HF_TOKEN)
    prompt = "Explain why Safetensors is safer than pickle for model files, in two sentences."
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150,
        temperature=0.2,
    )
    print("\nModel response:")
    print(response.choices[0].message.content)
```

Install the library first with `pip install huggingface_hub`. Run without a Hugging Face access key on October 5, 2026, it printed the following. Download and like counts change every day.

Output shown in the post:

```text
============================================================
Repository: google/gemma-4-31B-it
Author:     google
Downloads:  9,872,605 in the last 30 days
Likes:      4,023
Pipeline:   image-text-to-text
Tags:       ['transformers', 'safetensors', 'gemma4', 'image-text-to-text', 'conversational']
============================================================
Set HF_TOKEN to also send a test question. Metadata check done.
```

---

Full explanation: [What is Hugging Face, and why is it not just another chatbot?](https://analyticsmadesimple.com/tutorials/what-hugging-face-actually-is-open-source-hub/)
