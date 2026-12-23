# How to build a personal checklist for checking AI-generated work

> Companion code for [How to build a personal checklist for checking AI-generated work](https://analyticsmadesimple.com/tutorials/building-a-personal-ai-checklist/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)
- [`example.py`](./example.py)

## How to run

- `example.py` needs your own `synthetic_orders.csv` input file.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## SQL: the short version of the classic checklist

The prompting habit from the earlier post on prompts still pays off: ask for the SQL first, the explanation second, and tell the model to refuse to invent columns. The privacy habit from the post on pasting data into chat tools applies here too, so in any tool your company has not approved, share only the table layout and made-up sample rows.

```sql
-- Pre-ship micro check (keep next to the AI draft). 1) Grain uniqueness on the business key. 2) One-day totals vs trusted dashboard
SELECT COUNT(*) AS rows_n,
       COUNT(DISTINCT order_id) AS orders_n,
       ROUND(SUM(amount), 2) AS revenue
FROM analytics.certified.weekly_order_facts
WHERE week_end_date = DATE '2026-02-28';
```

This query counts the rows and the distinct orders for one week and adds up revenue. If the row count and the order count differ, some orders appear twice; if the revenue does not match your trusted dashboard for that week, the AI's draft is not ready to ship.

## Python notebooks

Notebooks are where AI shines and where quiet bugs hide. Typical examples are joining on the wrong column, a fill step that invents zeros, a grouping that changes what one row means, and file paths that only work on the author's computer. These gates catch most of them:

```python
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
```

This Python check joins orders to customers and stops with an error if the join adds rows (one order matched to two customers) or if more than 5% of orders found no customer. Run it after any AI-written merge, because both problems change totals without any visible error.

---

Full explanation: [How to build a personal checklist for checking AI-generated work](https://analyticsmadesimple.com/tutorials/building-a-personal-ai-checklist/)
