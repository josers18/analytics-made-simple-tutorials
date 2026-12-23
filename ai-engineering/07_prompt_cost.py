# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What does fine-tuning an AI model actually do? (https://analyticsmadesimple.com/tutorials/what-fine-tuning-actually-does-weights-prompts-rag/)
# License: MIT

# prompt_cost.py: what a long prompt costs at scale, before and after fine-tuning
# Prices and token counts are made-up placeholders; use your provider's current prices.
PRICE_IN = 0.15 / 1_000_000   # dollars per input token
PRICE_OUT = 0.60 / 1_000_000  # dollars per output token
REQUESTS_PER_MONTH = 50_000 * 30


def monthly_cost(prompt_tokens, answer_tokens):
    per_request = prompt_tokens * PRICE_IN + answer_tokens * PRICE_OUT
    return per_request * REQUESTS_PER_MONTH


long_prompt = monthly_cost(prompt_tokens=2_250, answer_tokens=45)  # rules + many examples every time
short_prompt = monthly_cost(prompt_tokens=42, answer_tokens=45)    # fine-tuned model, short instruction

print(f"Long prompt every call:   ${long_prompt:,.2f} a month")
print(f"Short prompt after tuning: ${short_prompt:,.2f} a month")
print(f"Difference:                ${long_prompt - short_prompt:,.2f} a month, before hosting costs")
