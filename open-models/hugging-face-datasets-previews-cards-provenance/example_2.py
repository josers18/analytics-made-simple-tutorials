# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to check a Hugging Face dataset before you train on it (https://analyticsmadesimple.com/tutorials/hugging-face-datasets-previews-cards-provenance/)
# License: MIT

import os
import pandas as pd
from datasets import Dataset

# A tiny made-up training set
df = pd.DataFrame({
    "instruction": ["Find the invoice total", "Find the vendor name"],
    "response": ["Total: $1,420.50", "Vendor: Example Freight Co."],
})
dataset = Dataset.from_pandas(df)
print(dataset)

# Upload to a private repository in your organization (needs a write token)
if os.getenv("HF_TOKEN"):
    dataset.push_to_hub("your-org/invoice-examples", private=True, token=os.getenv("HF_TOKEN"))
    print("Pushed to the Hub.")
else:
    print("Set HF_TOKEN with write access to upload.")
