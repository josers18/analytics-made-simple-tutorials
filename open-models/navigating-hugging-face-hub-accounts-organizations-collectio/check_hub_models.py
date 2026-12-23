# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to tell who posted an AI model on Hugging Face before you download it (https://analyticsmadesimple.com/tutorials/navigating-hugging-face-hub-accounts-organizations-collections/)
# License: MIT

# check_hub_models.py
import os
from huggingface_hub import HfApi

api = HfApi(token=os.getenv("HF_TOKEN"))  # a token is optional for public models

# 1. The five most-downloaded text-generation models from one organization
print("Most-downloaded text-generation models from Qwen:")
for m in api.list_models(author="Qwen", pipeline_tag="text-generation",
                         sort="downloads", limit=5):
    print(f"  {m.id:45} downloads: {m.downloads:>12,}")

# 2. Check that a model ships the files you expect before you download it
target = "Qwen/Qwen3-Coder-30B-A3B-Instruct"
files = api.list_repo_files(target)
print(f"\nFiles check for {target}:")
print(f"  Safetensors weights (the model’s learned numbers): {any(f.endswith('.safetensors') for f in files)}")
print(f"  Tokenizer:           {'tokenizer.json' in files}")
print(f"  Tokenizer config:    {'tokenizer_config.json' in files}")
print(f"  Pickle weights:      {any(f.endswith('.bin') for f in files)}")
