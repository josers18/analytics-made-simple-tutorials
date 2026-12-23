# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Which GLM model should you use? Zhipu AI's model tiers explained (https://analyticsmadesimple.com/tutorials/glm-capabilities-map/)
# License: MIT

# Monthly cost of one workload on three GLM tiers.
# Prices are Z.ai's list prices in USD per million tokens, checked October 3, 2026.
PRICES = {
    "glm-5.3":        {"input": 1.40, "output": 4.40},
    "glm-5.3-flashx": {"input": 0.37, "output": 1.25},
    "glm-5.3-flash":  {"input": 0.15, "output": 0.50},
}

# A made-up workload: 40 million tokens in and 4 million out each month
tokens_in, tokens_out = 40_000_000, 4_000_000

for model, p in PRICES.items():
    cost = tokens_in / 1e6 * p["input"] + tokens_out / 1e6 * p["output"]
    print(f"{model:15} ${cost:8.2f} a month")
