# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Intro to plotting for analysis (https://analyticsmadesimple.com/tutorials/pandas-plotting-for-analysis/)
# License: MIT

import pandas as pd
import matplotlib.pyplot as plt

sales = pd.DataFrame({
    "region": ["East", "West", "East", "West", "East", "North"],
    "amount": [42.5, 18.0, 91.25, 33.0, 12.0, 55.0],
    "order_date": pd.to_datetime([
        "2026-01-03", "2026-01-03", "2026-01-04",
        "2026-01-04", "2026-01-05", "2026-01-05",
    ]),
})

by_region = (
    sales.groupby("region", as_index=False)["amount"]
    .sum()
    .sort_values("amount", ascending=False)
)

print(by_region)

ax = by_region.plot(
    kind="bar",
    x="region",
    y="amount",
    legend=False,
    color="#c2410c",
    figsize=(8, 4.5),
)
ax.set_title("East leads total sales in this sample week")
ax.set_xlabel("Region")
ax.set_ylabel("Sales amount (USD)")
ax.tick_params(axis="x", rotation=0)
plt.tight_layout()
plt.savefig("sales_by_region.png", dpi=160)
plt.show()

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(by_region["region"], by_region["amount"], color="#c2410c")
ax.set_title("East leads total sales in this sample week")
ax.set_xlabel("Region")
ax.set_ylabel("Sales amount (USD)")

# Call out the top bar
top = by_region.iloc[0]
ax.annotate(
    f"Leader: {top['region']}",
    xy=(0, top["amount"]),
    xytext=(0.4, top["amount"] * 0.85),
    arrowprops=dict(arrowstyle="->", color="#292524"),
    fontsize=10,
)

fig.tight_layout()
fig.savefig("sales_by_region_annotated.png", dpi=160)
plt.show()
