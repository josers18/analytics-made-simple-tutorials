# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to read a Hugging Face model page before you download a model (https://analyticsmadesimple.com/tutorials/reading-hugging-face-model-page-model-cards-licenses-specs/)
# License: MIT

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
