# How to stay safe when you download AI models from Hugging Face

> Companion code for [How to stay safe when you download AI models from Hugging Face](https://analyticsmadesimple.com/tutorials/hugging-face-hub-safety-secrets-pickles-spaces-licenses/) on Analytics Made Simple.

## Files
- [`06_hub_security_check.py`](./06_hub_security_check.py)

## How to run

`pip install huggingface_hub`, then `python3 06_hub_security_check.py`.

## Building an automatic security check

You can automate a lot of this checking with a short Python script using `huggingface_hub` that inspects a repository before any weights get downloaded. It checks the file format, flags old pickle files, pulls out the license, and warns you about commercial restrictions.

```python
# hub_security_check.py
from huggingface_hub import HfApi, ModelCard

api = HfApi()
PERMISSIVE = {"apache-2.0", "mit", "bsd-3-clause"}
NON_COMMERCIAL = {"cc-by-nc-4.0", "cc-by-nc-sa-4.0"}
PICKLE_ENDINGS = (".bin", ".pkl", ".pt", ".pth")


def check(repo_id):
    files = api.list_repo_files(repo_id)
    has_safetensors = any(f.endswith(".safetensors") for f in files)
    pickles = [f for f in files if f.endswith(PICKLE_ENDINGS)]
    license_id = str(ModelCard.load(repo_id).data.get("license", "unknown")).lower()

    if license_id in PERMISSIVE:
        legal = "commercial use allowed"
    elif license_id in NON_COMMERCIAL:
        legal = "blocked: non-commercial"
    else:
        legal = "needs a human to read the license"

    print(f"\n{repo_id}")
    print(f"  Safetensors weights: {has_safetensors}")
    print(f"  Pickle files:        {pickles[:3] or 'none'}")
    print(f"  License:             {license_id} ({legal})")
    print(f"  Load safely with:    use_safetensors=True" if has_safetensors else "  Do not load: pickle only")


for repo in ["Qwen/Qwen3.5-9B", "openai-community/gpt2"]:
    check(repo)
```

Run on October 5, 2026, without a token, it printed the following. GPT-2 ships an older pickle file next to its Safetensors file, which is why loading with `use_safetensors=True` matters.

Output shown in the post:

```text
Qwen/Qwen3.5-9B
  Safetensors weights: True
  Pickle files:        none
  License:             apache-2.0 (commercial use allowed)
  Load safely with:    use_safetensors=True

openai-community/gpt2
  Safetensors weights: True
  Pickle files:        ['pytorch_model.bin']
  License:             mit (commercial use allowed)
  Load safely with:    use_safetensors=True
```

---

Full explanation: [How to stay safe when you download AI models from Hugging Face](https://analyticsmadesimple.com/tutorials/hugging-face-hub-safety-secrets-pickles-spaces-licenses/)
