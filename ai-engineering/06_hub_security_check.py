# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to stay safe when you download AI models from Hugging Face (https://analyticsmadesimple.com/tutorials/hugging-face-hub-safety-secrets-pickles-spaces-licenses/)
# License: MIT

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
