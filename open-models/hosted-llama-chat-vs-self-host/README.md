# Should you use hosted Llama or run it yourself?

> Companion code for [Should you use hosted Llama or run it yourself?](https://analyticsmadesimple.com/tutorials/hosted-llama-chat-vs-self-host/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Hosted ids you can actually copy

A toy call should look roughly like this. Put your key in an environment variable (a setting stored outside your code), keep `max_tokens` small, and send three sample rows rather than the whole file. The model field is the exact id you copied today. This example uses OpenRouter, because Groq no longer serves Scout; on October 5, 2026, [OpenRouter’s Scout page](https://openrouter.ai/meta-llama/llama-4-scout) listed DeepInfra, Novita, and Google as providers. The `provider` lines pin one of them and turn off fallbacks, so your rows go to the company you chose.

```bash
curl -s https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "meta-llama/llama-4-scout",
    "provider": {"order": ["deepinfra"], "allow_fallbacks": false},
    "messages": [
      {"role": "user", "content": "Return one JSON object with sku and shelf_title. Input: SKU-1044, Blue mug 12oz, case of 6."}
    ],
    "max_tokens": 200
  }'
```

That request body is basically a location card written in curl form: host address, model id, one toy SKU (a product stock code), and a tight token cap. Together wants a different base address and often the model's full repository name with a capital L (its folder name on Hugging Face). Bedrock wants a request signed with your Amazon cloud credentials, not a simple Bearer key pointed at a Groq hostname. Prices move often, so do not copy a blog's quoted $0.11 straight into a budget; open the host's own pricing page the morning you actually start. That $47.20 charge in the story above was not one single call. Someone pasted the full CSV, disliked the JSON (a structured text format that programs read) that came back, pasted it again, and then asked for a cleaner pass on top of that. Three large prompts, long outputs, and a playground that does not warn you the way a finance system would.

---

Full explanation: [Should you use hosted Llama or run it yourself?](https://analyticsmadesimple.com/tutorials/hosted-llama-chat-vs-self-host/)
