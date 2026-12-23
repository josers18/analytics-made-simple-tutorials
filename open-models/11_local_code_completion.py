# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Which AI coding models can you run on your own computer? (https://analyticsmadesimple.com/tutorials/code-specialized-open-models-light/)
# License: MIT

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "Qwen/Qwen2.5-Coder-1.5B"   # small enough for a laptop processor

# The code above and below your cursor.
before = '''def average_order_value(orders: list[dict]) -> float:
    """Return the mean of the 'total' field, or 0.0 for an empty list."""
'''
after = '''
    return round(total / len(orders), 2)
'''

tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=torch.float32)

# Wrap both sides in the fill-in-the-middle markers.
prompt = f"<|fim_prefix|>{before}<|fim_suffix|>{after}<|fim_middle|>"
inputs = tokenizer(prompt, return_tensors="pt")

# Stop when the model ends the gap or starts a new file.
stop_ids = tokenizer.convert_tokens_to_ids(["<|endoftext|>", "<|fim_prefix|>", "<|fim_pad|>"])

with torch.no_grad():
    out = model.generate(**inputs, max_new_tokens=40, do_sample=False,
                         eos_token_id=stop_ids)

middle = tokenizer.decode(out[0][inputs.input_ids.shape[1]:], skip_special_tokens=True)
print(before + middle + after)
