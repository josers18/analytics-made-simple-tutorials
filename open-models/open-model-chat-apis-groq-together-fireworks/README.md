# How to use open AI models through Groq, Together, and Fireworks

> Companion code for [How to use open AI models through Groq, Together, and Fireworks](https://analyticsmadesimple.com/tutorials/open-model-chat-apis-groq-together-fireworks/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## A worked example: $11.40 before standup

Below is a curl command that matches Groq's OpenAI-style path. Curl is a small command-line tool that sends a web request and prints what comes back. Put a real key into your environment as `$API_KEY`, and never paste a live key into a ticket or a gist.

```bash
# Toy call only. Public sentence. No vendor FAQs.
# Copy the model id from Groq’s list this week; names move.
export GROQ_API_KEY="$API_KEY"

curl https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer $GROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-oss-20b",
    "max_tokens": 64,
    "messages": [
      {"role": "user", "content": "Reply with one sentence: the warehouse delay was ours."}
    ]
  }'
```

You should get JSON back with `choices[0].message.content` and a `usage` object that counts your tokens. A 401 error means the key is wrong. A blocked-spend 400 on Groq means your cap worked, and a 404 on the model means the list has changed, so copy the id again from the console. Together uses `https://api.together.ai/v1/chat/completions` and Fireworks uses `https://api.fireworks.ai/inference/v1/chat/completions`. The JSON idea is the same on all three, but each host has its own address and its own model string.

---

Full explanation: [How to use open AI models through Groq, Together, and Fireworks](https://analyticsmadesimple.com/tutorials/open-model-chat-apis-groq-together-fireworks/)
