# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is Hugging Face, and why is it not just another chatbot? (https://analyticsmadesimple.com/tutorials/what-hugging-face-actually-is-open-source-hub/)
# License: MIT

# hub_inspection.py
import os
from huggingface_hub import HfApi, InferenceClient

# Optional free Hugging Face User Access Token (from huggingface.co/settings/tokens)
HF_TOKEN = os.getenv("HF_TOKEN")

api = HfApi(token=HF_TOKEN)

# 1. Inspect model repository metadata without downloading multi-gigabyte weights
model_id = "google/gemma-4-31B-it"
info = api.model_info(model_id)

print("=" * 60)
print(f"Repository: {info.id}")
print(f"Author:     {info.author}")
print(f"Downloads:  {info.downloads:,} in the last 30 days")
print(f"Likes:      {info.likes:,}")
print(f"Pipeline:   {info.pipeline_tag}")
print(f"Tags:       {info.tags[:5]}")
print("=" * 60)

# 2. Optional: send one test question through Hugging Face's hosted inference.
# This needs a token; without one, the script stops here.
if not HF_TOKEN:
    print("Set HF_TOKEN to also send a test question. Metadata check done.")
else:
    client = InferenceClient(api_key=HF_TOKEN)
    prompt = "Explain why Safetensors is safer than pickle for model files, in two sentences."
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150,
        temperature=0.2,
    )
    print("\nModel response:")
    print(response.choices[0].message.content)
