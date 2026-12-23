# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: When do you need the ChatGPT API instead of a ChatGPT subscription? (https://analyticsmadesimple.com/tutorials/chatgpt-api-and-builders-tools-light/)
# License: MIT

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
