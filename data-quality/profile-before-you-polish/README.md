# How to profile a messy data table before you clean it

> Companion code for [How to profile a messy data table before you clean it](https://analyticsmadesimple.com/tutorials/profile-before-you-polish/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)
- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)
- [`example_3.py`](./example_3.py)

## How to run

- `example_1.py` needs your own `orders_raw.csv` input file.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Shape, keys, and nulls

The examples assume a raw table named `orders_raw`. SQL dialects differ slightly (`FILTER`, `IFF`, and `IFNULL` are the usual differences), but the ideas carry over. If you are still building SQL skills, the [SQL series](https://analyticsmadesimple.com/series/sql/) covers the query (a written request for data) pieces, and here we assemble them into a quality pass.

```sql
SELECT
  COUNT(*) AS row_count,
  COUNT(DISTINCT order_id) AS distinct_order_id,
  COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_order_id_rows,
  COUNT(*) - COUNT(customer_id) AS null_customer_id,
  COUNT(*) - COUNT(order_ts) AS null_order_ts,
  ROUND(100.0 * (COUNT(*) - COUNT(customer_id)) / COUNT(*), 2) AS pct_null_customer_id
FROM orders_raw;
```

**Example output:**

## Numeric and date ranges

If `duplicate_order_id_rows` is above zero, you already have a uniqueness problem. That comes before any talk of cleaning up categories, because every total built on those rows is counted more than once.

```sql
SELECT
  MIN(amount) AS min_amount,
  MAX(amount) AS max_amount,
  AVG(amount) AS avg_amount,
  MIN(order_ts) AS min_order_ts,
  MAX(order_ts) AS max_order_ts
FROM orders_raw;
```

**Example output:**

## Category tails

A maximum amount of 9,999,999.99 might be a sentinel, which is a fake placeholder number that a system stores when it has no real value. An order date in 1970 is usually a Unix epoch accident, meaning the computer counted from zero. A negative amount might be a refund, which is fine, or a sign error, which is not. Profiling raises the question, and your business rules answer it.

```sql
SELECT
  status,
  COUNT(*) AS n,
  ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS pct
FROM orders_raw
GROUP BY status
ORDER BY n DESC;
```

**Example output:**

## Blank strings are not nulls

Run the same pattern for `region`, `channel`, `currency`, or any field people use to split totals in their reports. Look for near-duplicates such as `US`, `usa`, and `United States`. Also look for blank strings, and for catch-all groups like `Other` that quietly swallowed half the world.

```sql
SELECT
  COUNT(*) FILTER (WHERE customer_email IS NULL) AS null_email,
  COUNT(*) FILTER (WHERE customer_email = '') AS empty_email,
  COUNT(*) FILTER (WHERE TRIM(customer_email) = '') AS blankish_email
FROM orders_raw;
```

Many tools treat an empty string as "present," even though nothing is in it. Your completeness measure has to decide whether an empty string counts as missing. Profile both versions so the answer does not surprise you later.

## Python: the same flashlight in pandas

When the data is a file, or you already work in notebooks, pandas is fast for a first pass. The official pages for `DataFrame.describe`, missing data, and value counts are worth bookmarking, and they are listed in Sources.

```python
import pandas as pd

df = pd.read_csv("orders_raw.csv")

# Shape and dtypes
print(df.shape)
print(df.dtypes)

# Completeness: nulls and empty strings
nulls = df.isna().mean().sort_values(ascending=False)
empty_str = (df.select_dtypes("object").apply(lambda s: s.fillna("").str.strip().eq(""))).mean()
print(nulls.head(15))
print(empty_str.sort_values(ascending=False).head(15))

# Uniqueness on claimed keys
print(df["order_id"].duplicated().sum())
print(df.duplicated().sum())

# Ranges
print(df["amount"].describe())
print(df["order_ts"].min(), df["order_ts"].max())

# Categories: head and suspicious tail
print(df["status"].value_counts(dropna=False).head(20))
print(df["region"].value_counts(dropna=False).tail(20))
```

**Example:**

Many analysts keep a compact helper like this one around, so the same checks run the same way on every new file:

```python
def quick_profile(df, key_cols=None, cat_cols=None):
    key_cols = key_cols or []
    cat_cols = cat_cols or df.select_dtypes("object").columns.tolist()
    out = {
        "rows": len(df),
        "cols": df.shape[1],
        "null_pct": df.isna().mean().to_dict(),
        "dup_full_rows": int(df.duplicated().sum()),
    }
    for k in key_cols:
        out[f"dup_{k}"] = int(df.duplicated(subset=[k]).sum())
        out[f"nunique_{k}"] = int(df[k].nunique(dropna=False))
    for c in cat_cols:
        out[f"top_{c}"] = df[c].value_counts(dropna=False).head(5).to_dict()
    return out

profile = quick_profile(df, key_cols=["order_id"], cat_cols=["status", "region"])
print(profile)
```

Paste the printout into the ticket. Future you will be glad the evidence is still there.

## Cross-field checks beat single-column vanity

Null rates for single columns are necessary but they are not enough on their own. Add a few rules that compare two columns and match how your business works. Each one finds a contradiction that no single column can show.

```sql
SELECT
  COUNT(*) FILTER (WHERE status = 'paid' AND amount <= 0) AS paid_nonpositive,
  COUNT(*) FILTER (WHERE status = 'refunded' AND amount > 0) AS refund_positive,
  COUNT(*) FILTER (WHERE order_ts::date < DATE '2000-01-01') AS ancient_dates,
  COUNT(*) FILTER (WHERE customer_id IS NULL AND amount > 100) AS high_value_orphan
FROM orders_raw;
```

This query counts four kinds of contradictions in the orders table: paid orders with no positive amount, refunds with a positive amount, impossibly old dates, and large orders with no customer. Each count should be zero; anything else points you to rows to inspect.

The same rules in pandas look like this:

```python
rules = {
    "paid_nonpositive": ((df["status"].str.lower() == "paid") & (df["amount"] <= 0)).sum(),
    "ancient_dates": (pd.to_datetime(df["order_ts"], errors="coerce") < "2000-01-01").sum(),
    "high_value_orphan": (df["customer_id"].isna() & (df["amount"] > 100)).sum(),
}
print(rules)
```

Each rule that returns a number above zero is a story to investigate, and a silent `dropna` would have hidden it.

---

Full explanation: [How to profile a messy data table before you clean it](https://analyticsmadesimple.com/tutorials/profile-before-you-polish/)
