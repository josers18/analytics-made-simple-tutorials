# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to build a personal checklist for checking AI-generated work (https://analyticsmadesimple.com/tutorials/building-a-personal-ai-checklist/)
# License: MIT

# Minimal post-AI merge guard
import pandas as pd

left = pd.read_csv("synthetic_orders.csv")
right = pd.read_csv("synthetic_customers.csv")

before = len(left)
merged = left.merge(right, on="customer_id", how="left", validate="m:1")
after = len(merged)

assert after == before, f"fan-out: {before} -> {after}"
assert merged["customer_id"].isna().mean() < 0.05, "too many unmatched customers"
print("merge gate passed", after)
