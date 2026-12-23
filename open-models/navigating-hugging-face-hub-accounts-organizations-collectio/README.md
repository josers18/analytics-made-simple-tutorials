# How to tell who posted an AI model on Hugging Face before you download it

> Companion code for [How to tell who posted an AI model on Hugging Face before you download it](https://analyticsmadesimple.com/tutorials/navigating-hugging-face-hub-accounts-organizations-collections/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)
- [`check_hub_models.py`](./check_hub_models.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Managing local storage and cache directories

Behind the scenes, Hugging Face stores files by content, using shortcuts called symbolic links, so it never downloads the same file twice. Each version lives in its own folder named after its commit, a unique ID for that save point. To avoid running out of space, set the `HF_HOME` environment variable, a setting your computer passes to programs. That moves the folder of downloaded files to a separate drive or shared network storage instead.

```bash
# Point the cache at a drive with more space
export HF_HOME="/Volumes/BigDrive/huggingface_cache"

# See what is cached and how much space it uses
hf cache list

# Remove a model you no longer need (preview it first with --dry-run)
hf cache rm model/openai-community/gpt2 --dry-run
hf cache rm model/openai-community/gpt2
```

`hf cache list` shows each cached model and dataset with its size, so you can remove old experiments with `hf cache rm` and keep the ones you still use. The `hf` command replaced the older `huggingface-cli` name in recent versions of the library.

## Automating discovery with Python

The `huggingface_hub` Python library gives you functions to search verified organizations, check starred items, and manage collections directly in code.

```python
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
```

Run on October 5, 2026, with `huggingface_hub` 1.33.0 and no token, it printed the following. The list and counts change over time.

Output shown in the post:

```text
Most-downloaded text-generation models from Qwen:
  Qwen/Qwen3-0.6B                               downloads:   30,037,022
  Qwen/Qwen3-8B                                 downloads:   10,080,256
  Qwen/Qwen2.5-0.5B-Instruct                    downloads:    8,635,884
  Qwen/Qwen2.5-7B-Instruct                      downloads:    8,272,384
  Qwen/Qwen3-4B                                 downloads:    7,637,056

Files check for Qwen/Qwen3-Coder-30B-A3B-Instruct:
  Safetensors weights (the model’s learned numbers): True
  Tokenizer:           True
  Tokenizer config:    True
  Pickle weights:      False
```

---

Full explanation: [How to tell who posted an AI model on Hugging Face before you download it](https://analyticsmadesimple.com/tutorials/navigating-hugging-face-hub-accounts-organizations-collections/)
