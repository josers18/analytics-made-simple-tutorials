# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to check a Hugging Face dataset before you train on it (https://analyticsmadesimple.com/tutorials/hugging-face-datasets-previews-cards-provenance/)
# License: MIT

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
