# When do you need the ChatGPT API instead of a ChatGPT subscription?

> Companion code for [When do you need the ChatGPT API instead of a ChatGPT subscription?](https://analyticsmadesimple.com/tutorials/chatgpt-api-and-builders-tools-light/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## 4. Estimate the bill before you build

API use is billed in tokens, which are small chunks of text, roughly three quarters of a word each in English. You pay for the tokens you send (the question, your instructions, and any document text) and for the tokens the model writes back, at a price per million tokens that depends on the model. This short Python program estimates a month of the policy bot. The prices in it are example rates for teaching, not OpenAI's, so swap in the live numbers from [OpenAI's pricing page](https://openai.com/api/pricing/) before you show anyone a budget.

```python
# Example rates only, not OpenAI's. Look up the live prices before you budget.
PRICE_IN_PER_M = 1.00   # dollars per million tokens sent to the model
PRICE_OUT_PER_M = 4.00  # dollars per million tokens the model writes back

questions_per_day = 200
workdays = 22
tokens_out = 300  # a short answer

# Same bot, two designs: send a one-page summary, or the whole handbook
for design, tokens_in in [("one-page summary", 3_000), ("whole handbook", 30_000)]:
    monthly_in = questions_per_day * workdays * tokens_in
    monthly_out = questions_per_day * workdays * tokens_out
    cost = monthly_in / 1e6 * PRICE_IN_PER_M + monthly_out / 1e6 * PRICE_OUT_PER_M
    print(f"{design}: {monthly_in:,} tokens in, {monthly_out:,} out, about ${cost:,.2f} a month")
```

Running it prints:

Output shown in the post:

```text
one-page summary: 13,200,000 tokens in, 1,320,000 out, about $18.48 a month
whole handbook: 132,000,000 tokens in, 1,320,000 out, about $137.28 a month
```

---

Full explanation: [When do you need the ChatGPT API instead of a ChatGPT subscription?](https://analyticsmadesimple.com/tutorials/chatgpt-api-and-builders-tools-light/)
