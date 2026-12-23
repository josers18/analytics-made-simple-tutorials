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

daily = (
    sales.groupby("order_date", as_index=False)["amount"]
    .sum()
    .sort_values("order_date")
)

ax = daily.plot(
    kind="line",
    x="order_date",
    y="amount",
    marker="o",
    legend=False,
    color="#1e40af",
    figsize=(8, 4.5),
)
ax.set_title("Daily sales amount, sample week")
ax.set_xlabel("Order date")
ax.set_ylabel("Sales amount (USD)")
plt.tight_layout()
plt.savefig("sales_daily.png", dpi=160)
plt.show()
