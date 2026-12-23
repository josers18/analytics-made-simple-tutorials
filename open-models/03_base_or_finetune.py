# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Should you download a base, fine-tuned, or instruct AI model? (https://analyticsmadesimple.com/tutorials/open-model-landscape-foundations-fine-tunes-instruct/)
# License: MIT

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
