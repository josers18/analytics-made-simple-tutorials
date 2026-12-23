# The easiest way to try open AI models like Llama is a hosted chat website

> Companion code for [The easiest way to try open AI models like Llama is a hosted chat website](https://analyticsmadesimple.com/tutorials/easiest-path-hosted-open-model-chat/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Worked example: 70 minutes for nine lines

Here is the thank-you as it sat in your Notes app, wrapped in an optional API call in case you prefer a script to a send button:

```bash
# First hosted session. Public toy only.
# Do this in a playground, or (optional) hit the Groq chat API.
# Never paste a live key into Slack, a ticket, or this file.
# In the shell only:
# export GROQ_API_KEY="paste-your-key-here-in-the-terminal"
curl https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer $GROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen/qwen3.8-27b",
    "messages": [
      {"role": "user", "content": "Rewrite this public thank-you in nine short lines. Keep aisle 4 and Thursday. Text: Thanks for the warehouse walkthrough. The slotting map on aisle 4 was the piece we needed. Attached is the one-pager. See you Thursday."}
    ]
  }'
```

The curl command is there to show you can talk to a named open model without a compiler. The playground does the same job with a send button, so use whichever feels easier. If the model id comes back with a 404 error, the host has moved its list, and Groq did exactly that to older Llama ids in August 2026. Open the picker, paste the new id, and keep the toy prompt. If you do not want an API key (a password that lets a program use the service) yet, skip the script and use the checklist below.

---

Full explanation: [The easiest way to try open AI models like Llama is a hosted chat website](https://analyticsmadesimple.com/tutorials/easiest-path-hosted-open-model-chat/)
