# Should you download a base, fine-tuned, or instruct AI model?

> Companion code for [Should you download a base, fine-tuned, or instruct AI model?](https://analyticsmadesimple.com/tutorials/open-model-landscape-foundations-fine-tunes-instruct/) on Analytics Made Simple.

## Files
- [`03_base_or_finetune.py`](./03_base_or_finetune.py)

## How to run

`pip install huggingface_hub transformers`, then `python3 03_base_or_finetune.py`.

## Checking a model's chat template in Python

The short program below reads the card of two current models on the Hugging Face Hub, [Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B) and its base version, and reports which is a fine-tune and whether each ships a chat template. It needs the huggingface_hub and transformers libraries (packages of ready-made code) and an internet connection.

```python
from huggingface_hub import model_info
from transformers import AutoTokenizer


def describe(repo_id):
    """Say whether a Hub model is a base model or a fine-tune, and whether it ships a chat template."""
    card = model_info(repo_id).card_data
    parents = (card.base_model if card else None) or []
    if isinstance(parents, str):
        parents = [parents]
    kind = f"fine-tuned from {', '.join(parents)}" if parents else "base model (no parent listed)"
    has_template = AutoTokenizer.from_pretrained(repo_id).chat_template is not None
    print(f"{repo_id}\n  {kind}\n  chat template: {'yes' if has_template else 'no'}")


for repo in ["Qwen/Qwen3.5-0.8B", "Qwen/Qwen3.5-0.8B-Base"]:
    describe(repo)
```

Running it on October 4, 2026 printed:

Output shown in the post:

```text
Qwen/Qwen3.5-0.8B
  fine-tuned from Qwen/Qwen3.5-0.8B-Base
  chat template: yes
Qwen/Qwen3.5-0.8B-Base
  base model (no parent listed)
  chat template: yes
```

---

Full explanation: [Should you download a base, fine-tuned, or instruct AI model?](https://analyticsmadesimple.com/tutorials/open-model-landscape-foundations-fine-tunes-instruct/)
