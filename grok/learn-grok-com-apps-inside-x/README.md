# How to find and open Grok on the web, on your phone, or in X

> Companion code for [How to find and open Grok on the web, on your phone, or in X](https://analyticsmadesimple.com/tutorials/learn-grok-com-apps-inside-x/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs an API key.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Comparing the three places side by side

To see what the developer route looks like, here is a short Python script that sends one question to the xAI servers. It is only for readers who write code, and you can skip it if you do not. It follows the [xAI quickstart](https://docs.x.ai/docs/tutorial), which as of October 2, 2026 uses the `/v1/responses` address and the `grok-4.7` model. Model names change often, so check the [models page](https://docs.x.ai/docs/models) before you run it.

```python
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
```

This code skips every chat screen and talks to the model directly. It reads your key from an environment variable, a setting stored outside the code so the key never ends up in a shared file, and stops with a message if the key is missing. That lets you build Grok into your own backend scripts, the programs that run behind an app or website. You can run it on a schedule, trigger it from a webhook (an automatic message that another app sends when something happens) or connect it to a database. The flexibility is high, but it takes setup that typing into a browser tab does not.

---

Full explanation: [How to find and open Grok on the web, on your phone, or in X](https://analyticsmadesimple.com/tutorials/learn-grok-com-apps-inside-x/)
