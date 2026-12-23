# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to find and open Grok on the web, on your phone, or in X (https://analyticsmadesimple.com/tutorials/learn-grok-com-apps-inside-x/)
# License: MIT

import os
import sys

import requests

api_key = os.environ.get("XAI_API_KEY")
if not api_key:
    sys.exit("Set XAI_API_KEY first (create one at console.x.ai).")

response = requests.post(
    "https://api.x.ai/v1/responses",
    headers={"Authorization": f"Bearer {api_key}"},
    json={
        "model": "grok-4.7",
        "input": "Explain quantum computing in exactly one clear sentence.",
    },
    timeout=60,
)
response.raise_for_status()
print(response.json())
