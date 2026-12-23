# When to choose Qwen over Claude, ChatGPT, or Llama

> Companion code for [When to choose Qwen over Claude, ChatGPT, or Llama](https://analyticsmadesimple.com/tutorials/when-qwen-fits-vs-claude-chatgpt-llama/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## The multi-model routing blueprint

A routing gateway can be as simple as one function that looks at the request and picks where to send it. Here is a small Python example.

```python
# A tiny routing gateway: pick where each request goes
PRIVATE_QWEN = "http://private-vpc.internal:8000/v1/chat/completions"  # Qwen3.8-27B on your servers
MODEL_STUDIO = "https://YOUR-WORKSPACE-ID.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1"  # hosted Qwen
CLAUDE = "https://api.anthropic.com/v1/messages"  # Claude Opus 5.5
OPENAI = "https://api.openai.com/v1/responses"  # GPT-6 models


def route_model_request(prompt: str, is_sensitive: bool, target_lang: str) -> str:
    if is_sensitive:  # private data never leaves your network
        return PRIVATE_QWEN
    if target_lang in ["ja", "zh", "ko", "ar"]:  # languages Llama 4 does not list
        return MODEL_STUDIO
    if "contract" in prompt.lower() or "indemnification" in prompt.lower():
        return CLAUDE
    return OPENAI


examples = [
    ("Driver passport scan for customs", True, "en"),
    ("お届け予定日を教えてください", False, "ja"),
    ("Compare the indemnification clauses in these two contracts", False, "en"),
    ("Draft a friendly reminder email about Friday's deadline", False, "en"),
]
for prompt, sensitive, lang in examples:
    print(f"{prompt[:40]:<42} -> {route_model_request(prompt, sensitive, lang)}")
```

Running it prints where each example request would go:

Output shown in the post:

```text
Driver passport scan for customs           -> http://private-vpc.internal:8000/v1/chat/completions
お届け予定日を教えてください                             -> https://YOUR-WORKSPACE-ID.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1
Compare the indemnification clauses in t   -> https://api.anthropic.com/v1/messages
Draft a friendly reminder email about Fr   -> https://api.openai.com/v1/responses
```

---

Full explanation: [When to choose Qwen over Claude, ChatGPT, or Llama](https://analyticsmadesimple.com/tutorials/when-qwen-fits-vs-claude-chatgpt-llama/)
