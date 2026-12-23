# DeepSeek thinking mode: why its step-by-step reasoning is not proof

> Companion code for [DeepSeek thinking mode: why its step-by-step reasoning is not proof](https://analyticsmadesimple.com/tutorials/deepseek-thinking-mode-scratch-not-proof/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)

## How to run

- `example_2.py` needs a model server running on your computer.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## 3.7 percent in Slack, 2.1 on the sheet

You can check that arithmetic yourself, and you do not need DeepSeek to do it.

```python
billed = 412_800
cogs = 397_526
returns = 14_280
cogs_recovered = 7_376

naive = (billed - cogs) / billed
net_rev = billed - returns
net_cogs = cogs - cogs_recovered
after = (net_rev - net_cogs) / net_rev

print(round(naive * 100, 1))
print(round(after * 100, 1))
```

That prints `3.7`, then `2.1`. The naive path is ($412,800 minus $397,526) divided by $412,800. The path after returns uses net revenue of $398,520 and net COGS of $390,150, for a contribution of $8,370. The returns tab actually held 47 refund threads, but volume was only ever mentioned as "some returns," so the model never asked for the exact sum.

## reasoning_content is a scratch pad

Here is the smallest bit of Python that keeps the two fields separate; swap in a real key from an environment variable (a setting stored outside your code), never from a chat log someone might screenshot.

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_DEEPSEEK_API_KEY",
    base_url="https://api.deepseek.com",
)

response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {
            "role": "user",
            "content": (
                "Contribution margin from billed 412800 and cogs 397526. "
                "Returns total 14280. Recovered cogs 7376. "
                "Do not treat this reply as an audit."
            ),
        }
    ],
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

scratch = response.choices[0].message.reasoning_content or ""
final = response.choices[0].message.content or ""
print("scratch_words", len(scratch.split()))
print("final", final)
```

Print `scratch_words` so you can see that the dump is only a length, not a certificate, and print `final` so you know exactly which string you are allowed to quote after a sheet check. If you stream the response, the docs say the chunks accumulate `delta.reasoning_content` first, then `delta.content`, so the split stays the same either way. Do not concatenate the two into one Slack paste.

---

Full explanation: [DeepSeek thinking mode: why its step-by-step reasoning is not proof](https://analyticsmadesimple.com/tutorials/deepseek-thinking-mode-scratch-not-proof/)
