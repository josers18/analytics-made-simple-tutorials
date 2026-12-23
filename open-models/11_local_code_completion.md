# Which AI coding models can you run on your own computer?

> Companion code for [Which AI coding models can you run on your own computer?](https://analyticsmadesimple.com/tutorials/code-specialized-open-models-light/) on Analytics Made Simple.

## Files
- [`11_local_code_completion.py`](./11_local_code_completion.py)

## How to run

`pip install torch transformers`, then `python3 11_local_code_completion.py`. The first run downloads the model.

## A fill-in-the-middle script in Python

Install the two libraries first with `pip install torch transformers`, because the script needs both. The first run downloads the model, about 3 GB.

```python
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
```

We ran it on October 4, 2026, and the model filled the gap with one line:

Output shown in the post:

```text
def average_order_value(orders: list[dict]) -> float:
    """Return the mean of the 'total' field, or 0.0 for an empty list."""
    total = sum(order['total'] for order in orders)
    return round(total / len(orders), 2)
```

---

Full explanation: [Which AI coding models can you run on your own computer?](https://analyticsmadesimple.com/tutorials/code-specialized-open-models-light/)
