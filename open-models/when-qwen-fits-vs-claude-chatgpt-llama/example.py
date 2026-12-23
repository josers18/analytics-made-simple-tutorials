# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: When to choose Qwen over Claude, ChatGPT, or Llama (https://analyticsmadesimple.com/tutorials/when-qwen-fits-vs-claude-chatgpt-llama/)
# License: MIT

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
