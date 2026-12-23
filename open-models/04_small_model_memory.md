# A guide to small open AI models: Mistral, Gemma, Phi, and Qwen

> Companion code for [A guide to small open AI models: Mistral, Gemma, Phi, and Qwen](https://analyticsmadesimple.com/tutorials/mistral-gemma-phi-open-model-map/) on Analytics Made Simple.

## Files
- [`04_small_model_memory.py`](./04_small_model_memory.py)

## How to run

`python3 04_small_model_memory.py`

## How much memory will each one need?

Start with simple arithmetic: memory for the weights, the numbers the model learned, is roughly the parameter count times the bytes stored for each one. The script below does that for six of the models above, using the counts from their cards. It needs only Python, with nothing extra to install.

```python
# Rough memory for the model weights alone, from the parameter counts on each
# model's Hugging Face card (checked October 4, 2026). Add room for the
# conversation cache on top.
MODELS = {
    "Gemma 4 E4B": 8.0,          # 4.5B effective, 8B with embeddings
    "Phi-4-mini": 3.8,
    "Ministral 3 8B": 8.9,
    "Qwen3.5-9B": 9.7,
    "Gemma 4 12B": 12.0,
    "Qwen3.8-27B": 27.8,
}
BYTES_PER_PARAM = {"16-bit": 2.0, "4-bit (Q4_K_M)": 4.5 / 8}

print(f"{'model':16} {'16-bit':>8} {'4-bit':>8}")
for name, billions in MODELS.items():
    full = billions * BYTES_PER_PARAM["16-bit"]
    small = billions * BYTES_PER_PARAM["4-bit (Q4_K_M)"]
    print(f"{name:16} {full:6.1f} GB {small:6.1f} GB")
```

Running it prints the full-size and 4-bit memory for each model:

Output shown in the post:

```text
model              16-bit    4-bit
Gemma 4 E4B        16.0 GB    4.5 GB
Phi-4-mini          7.6 GB    2.1 GB
Ministral 3 8B     17.8 GB    5.0 GB
Qwen3.5-9B         19.4 GB    5.5 GB
Gemma 4 12B        24.0 GB    6.8 GB
Qwen3.8-27B        55.6 GB   15.6 GB
```

---

Full explanation: [A guide to small open AI models: Mistral, Gemma, Phi, and Qwen](https://analyticsmadesimple.com/tutorials/mistral-gemma-phi-open-model-map/)
