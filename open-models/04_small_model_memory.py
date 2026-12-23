# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: A guide to small open AI models: Mistral, Gemma, Phi, and Qwen (https://analyticsmadesimple.com/tutorials/mistral-gemma-phi-open-model-map/)
# License: MIT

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
