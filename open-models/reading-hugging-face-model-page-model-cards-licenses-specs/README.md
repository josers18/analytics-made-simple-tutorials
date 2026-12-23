# How to read a Hugging Face model page before you download a model

> Companion code for [How to read a Hugging Face model page before you download a model](https://analyticsmadesimple.com/tutorials/reading-hugging-face-model-page-model-cards-licenses-specs/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`check_model_config.py`](./check_model_config.py)

## How to run

- `example_1.py` needs a newer `transformers` install and the model it names.
- `check_model_config.py` needs network access.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Chat templates and special tokens

If your app sends plain text without those markers, the model will often make up both sides of the conversation or ramble without stopping. Most modern model pages include a ready-made chat template inside `tokenizer_config.json` that formats your messages automatically.

```python
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen3-Coder-30B-A3B-Instruct")

messages = [
    {"role": "system", "content": "You are a helpful assistant for a small bakery."},
    {"role": "user", "content": "List three ways to keep bread fresh."},
]

# Format the conversation exactly the way this model was trained to read it
prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
print(prompt)
```

It needs `pip install transformers jinja2` and only downloads the small files that split text into tokens. Run on October 3, 2026, it printed.

## Checking a model's config file in Python

Instead of scrolling through long web pages, engineers often check a model's architecture with code, by pulling the small `config.json` file straight from the Hub. This script reads the model’s design without downloading the large weight files.

```python
# check_model_config.py
import json
from urllib.request import urlopen

model_id = "Qwen/Qwen3-Coder-30B-A3B-Instruct"
url = f"https://huggingface.co/{model_id}/raw/main/config.json"
config = json.load(urlopen(url))

layers = config["num_hidden_layers"]
q_heads = config["num_attention_heads"]
kv_heads = config["num_key_value_heads"]
head_dim = config.get("head_dim") or config["hidden_size"] // q_heads  # some models list it directly

print(f"Model:               {model_id}")
print(f"Layers:              {layers}")
print(f"Query heads:         {q_heads}")
print(f"Key-value heads:     {kv_heads} (grouped {q_heads // kv_heads} to 1)")
print(f"Max positions:       {config['max_position_embeddings']:,}")

# Memory the conversation cache needs per token, at 2 bytes per number (16-bit)
per_token = 2 * layers * kv_heads * head_dim * 2
for tokens in (8_000, 32_000):
    print(f"Cache for {tokens:,} tokens: {per_token * tokens / 1e9:.2f} GB per conversation")
```

Run on October 3, 2026, it printed.

Output shown in the post:

```text
Model:               Qwen/Qwen3-Coder-30B-A3B-Instruct
Layers:              48
Query heads:         32
Key-value heads:     4 (grouped 8 to 1)
Max positions:       262,144
Cache for 8,000 tokens: 0.79 GB per conversation
Cache for 32,000 tokens: 3.15 GB per conversation
```

---

Full explanation: [How to read a Hugging Face model page before you download a model](https://analyticsmadesimple.com/tutorials/reading-hugging-face-model-page-model-cards-licenses-specs/)
