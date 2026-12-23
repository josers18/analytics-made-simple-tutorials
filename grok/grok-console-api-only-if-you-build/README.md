# Should you use the Grok API? Only if you are building an app

> Companion code for [Should you use the Grok API? Only if you are building an app](https://analyticsmadesimple.com/tutorials/grok-console-api-only-if-you-build/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)
- [`example.py`](./example.py)

## How to run

- `example.py` needs an API key.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Keys, the base address, and your first request

For a toy prompt, we want a one-sentence definition of what one row means (analysts call this the grain) that a new analyst can paste into a readme file. One row is one shipment, and the columns are `ship_date`, `units`, and `region`. The task is small enough to read, and a wrong answer is easy to spot. If the model says "one row is a customer," you caught it.

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "One row is one shipment. Columns: ship_date, units, region. Write a one-sentence grain definition a new analyst can paste into a README."
  }'
```

If `$XAI_API_KEY` is empty, you will get an authentication error and no sentence. A chat-plan password gives the same error, because Console keys start with `xai-` (checked August 2026) and nothing else works as a key. Your Microsoft login is not a key, and neither is your SuperGrok login cookie.

## Calling the API from Python

You can call the same service with xAI's own software development kit (SDK), which is a ready-made library for a programming language. Many teams already use the OpenAI Python library, and the xAI docs checked in August 2026 show that it works if you point `base_url` at `https://api.x.ai/v1` and pass the xAI key. Install it with `pip install openai`, and pin exact versions in real apps so an update cannot surprise you. The snippet below is the smallest path that prints text.

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input="One row is one shipment. Columns: ship_date, units, region. Write a one-sentence grain definition a new analyst can paste into a README.",
)

print(response.output_text)
```

Two details tend to bite. First, `base_url` must be the xAI address, because if you leave the OpenAI default, you will bill the wrong vendor or fail to sign in. Second, the method is `client.responses.create` in this snippet, which matches the curl command. Older examples online still show `chat.completions.create` with a `messages` list, and both styles worked on this API family in the docs checked in August 2026. Pick one, log the request id, and do not mix snippets from three blogs in one file.

---

Full explanation: [Should you use the Grok API? Only if you are building an app](https://analyticsmadesimple.com/tutorials/grok-console-api-only-if-you-build/)
