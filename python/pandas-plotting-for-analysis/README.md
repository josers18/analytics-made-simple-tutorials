# Intro to plotting for analysis

> Companion code for [Intro to plotting for analysis](https://analyticsmadesimple.com/tutorials/pandas-plotting-for-analysis/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)
- [`example_3.py`](./example_3.py)
- [`example_4.py`](./example_4.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## From group-by to bar chart

Start from a summary table you already trust. Do not plot a mess of raw rows when the question is "by region." Add up the numbers first, as the earlier post on grouping showed, and then plot.

```python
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
```

**What that code draws:**

## Lines for time, not for categories

A line suggests a smooth path from one point to the next. Use one when the horizontal axis is ordered time or another ordered sequence. Do not connect "East, West, North" with a line, because that invents a path that does not exist.

```python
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
```

**What that code draws:**

## A little more control with matplotlib objects

The pandas `.plot()` shortcut is great until you need a callout. At that point you step one level down to the axes object, which is the drawing area of the chart, and you already get it back as `ax` from many plot calls.

```python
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
```

**What that code draws:**

## Worked example: a weekly region story

Suppose your question is: Which region should get the next support hire if we staff by recent sales volume? You are not making art. You are ranking volume with context.

```python
import pandas as pd
import matplotlib.pyplot as plt

# Pretend this is the output of a clean pipeline (the earlier cleaning posts)
weekly = pd.DataFrame({
    "region": ["East", "West", "North", "South"],
    "orders": [120, 95, 40, 22],
    "sales": [18400, 15100, 6200, 3100],
})

weekly = weekly.sort_values("sales", ascending=True)  # horizontal bars read well

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(weekly["region"], weekly["sales"], color="#0f766e")
ax.set_title("Sales by region: East and West dominate this week")
ax.set_xlabel("Sales (USD)")
ax.set_ylabel("")
for i, row in weekly.reset_index(drop=True).iterrows():
    ax.text(row["sales"] + 200, i, f"{int(row['orders'])} orders", va="center", fontsize=9)
fig.tight_layout()
fig.savefig("region_support_context.png", dpi=160)
plt.show()

print("Share-ready sentence:")
print(
    "East and West produced most sales this week; "
    "South volume is small even if percent growth looks loud."
)
```

The labels on the bars add order counts, so the sales figure alone does not hide the workload. That is analysis plotting, which means adding context that answers the decision and leaving out chart junk.

---

Full explanation: [Intro to plotting for analysis](https://analyticsmadesimple.com/tutorials/pandas-plotting-for-analysis/)
