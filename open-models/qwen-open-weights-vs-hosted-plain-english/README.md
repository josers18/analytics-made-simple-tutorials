# Should you download Qwen or use Alibaba's hosted service?

> Companion code for [Should you download Qwen or use Alibaba's hosted service?](https://analyticsmadesimple.com/tutorials/qwen-open-weights-vs-hosted-plain-english/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)
- [`commands.sh`](./commands.sh)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## The economic break-even: tokens versus GPU hours

The script below does that math, so you can put in your own prices. It uses [OpenRouter’s Qwen3.8-27B prices](https://openrouter.ai/qwen/qwen3.8-27b) ($0.425 per million input tokens and $2.55 per million output tokens) and [Lambda’s on-demand H100 price](https://lambda.ai/pricing), all checked October 5, 2026. It needs only Python.

```python
# Prices checked October 5, 2026; check the live pages before you budget.
HOSTED_IN = 0.425        # dollars per million input tokens (OpenRouter, Qwen3.8-27B)
HOSTED_OUT = 2.55        # dollars per million output tokens
INPUT_SHARE = 0.75       # reading forms: about three tokens in for every one out
GPU_PER_HOUR = 3.29      # one H100 80GB, on demand (Lambda)

hosted_per_million = HOSTED_IN * INPUT_SHARE + HOSTED_OUT * (1 - INPUT_SHARE)
gpu_per_day = GPU_PER_HOUR * 24
break_even = gpu_per_day / hosted_per_million

print(f"Hosted, blended: ${hosted_per_million:.2f} per million tokens")
print(f"Own GPU: ${gpu_per_day:.2f} per day, busy or idle")
print(f"Break-even: about {break_even:.0f} million tokens a day\n")
print(f"{'tokens a day':>14} | {'hosted':>9} | {'own GPU':>9}")
for millions in (1, 10, 50, 100, 200):
    print(f"{millions:>12}M | ${millions * hosted_per_million:>8.2f} | ${gpu_per_day:>8.2f}")
```

Running it prints:

Output shown in the post:

```text
Hosted, blended: $0.96 per million tokens
Own GPU: $78.96 per day, busy or idle
Break-even: about 83 million tokens a day

  tokens a day |    hosted |   own GPU
           1M | $    0.96 | $   78.96
          10M | $    9.56 | $   78.96
          50M | $   47.81 | $   78.96
         100M | $   95.62 | $   78.96
         200M | $  191.25 | $   78.96
```

## vLLM, Ollama, and PagedAttention compared

With modern serving software, a private Qwen server takes only a few commands. Here is how to start Qwen3.8-27B with vLLM on one 80 GB card and send it a test request. The settings follow the [model card](https://huggingface.co/Qwen/Qwen3.8-27B); check it for the newest options before you deploy.

```bash
# Start a private server that speaks the OpenAI format
vllm serve Qwen/Qwen3.8-27B \
    --port 8000 \
    --max-model-len 32768 \
    --reasoning-parser qwen3

# Send it one test request
curl http://localhost:8000/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{
        "model": "Qwen/Qwen3.8-27B",
        "messages": [
            {"role": "system", "content": "You are a precise customs manifest parser."},
            {"role": "user", "content": "Extract harmonized tariff codes from container bill #98421."}
        ],
        "temperature": 0.1
    }'
```

---

Full explanation: [Should you download Qwen or use Alibaba's hosted service?](https://analyticsmadesimple.com/tutorials/qwen-open-weights-vs-hosted-plain-english/)
