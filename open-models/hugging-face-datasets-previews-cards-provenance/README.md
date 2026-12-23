# How to check a Hugging Face dataset before you train on it

> Companion code for [How to check a Hugging Face dataset before you train on it](https://analyticsmadesimple.com/tutorials/hugging-face-datasets-previews-cards-provenance/) on Analytics Made Simple.

## Files

- [`dataset_streaming_demo.py`](./dataset_streaming_demo.py)
- [`example_2.py`](./example_2.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Inspecting and streaming a dataset in Python

Here's a short script. It checks a dataset's details, looks at its column layout, and streams a few records over the web without downloading a single heavy file to your hard drive.

```python
# dataset_streaming_demo.py
import os
from datasets import load_dataset
from huggingface_hub import HfApi

api = HfApi(token=os.getenv("HF_TOKEN"))  # a token is optional for public datasets
dataset_id = "HuggingFaceFW/fineweb-edu"

# 1. Check the dataset's details and license without downloading it
info = api.dataset_info(dataset_id)
print(f"Dataset:   {dataset_id}")
print(f"License:   {[t for t in info.tags if t.startswith('license:')]}")

# 2. Stream three records; nothing large is saved to disk
ds = load_dataset(dataset_id, name="sample-10BT", split="train", streaming=True)
for i, record in enumerate(ds.take(3), start=1):
    print(f"Record {i}: education score {record['score']:.2f}, "
          f"{record['token_count']} tokens, {len(record['text']):,} characters")
```

It needs `pip install datasets`. Run on October 3, 2026, it printed.

Output shown in the post:

```text
Dataset:   HuggingFaceFW/fineweb-edu
License:   ['license:odc-by']
Record 1: education score 2.75, 845 tokens, 3,665 characters
Record 2: education score 2.56, 1055 tokens, 5,255 characters
Record 3: education score 3.12, 136 tokens, 628 characters
```

## Publishing your own dataset

Putting an internal company dataset up on the Hub for your team to train on is surprisingly simple with the `push_to_hub` method. This snippet turns a small table into a dataset and, if you set an access token, a password your code uses to sign in, with write access, uploads it to a private repository (a project folder that keeps every version of its files).

```python
import os
import pandas as pd
from datasets import Dataset

# A tiny made-up training set
df = pd.DataFrame({
    "instruction": ["Find the invoice total", "Find the vendor name"],
    "response": ["Total: $1,420.50", "Vendor: Example Freight Co."],
})
dataset = Dataset.from_pandas(df)
print(dataset)

# Upload to a private repository in your organization (needs a write token)
if os.getenv("HF_TOKEN"):
    dataset.push_to_hub("your-org/invoice-examples", private=True, token=os.getenv("HF_TOKEN"))
    print("Pushed to the Hub.")
else:
    print("Set HF_TOKEN with write access to upload.")
```

Run without a token, it printed.

Output shown in the post:

```text
Dataset({
    features: ['instruction', 'response'],
    num_rows: 2
})
Set HF_TOKEN with write access to upload.
```

---

Full explanation: [How to check a Hugging Face dataset before you train on it](https://analyticsmadesimple.com/tutorials/hugging-face-datasets-previews-cards-provenance/)
