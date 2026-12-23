# What does bad data mean? How to name the problem so you can fix it

> Companion code for [What does bad data mean? How to name the problem so you can fix it](https://analyticsmadesimple.com/tutorials/what-bad-data-actually-means/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)
- [`example.py`](./example.py)

## How to run

- `example.py` needs your own `tickets_raw.csv` input file.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: one messy export, five labels

A quick SQL (the standard language for asking a database for data) profile already separates the dimensions. The next post in the series digs into profiling, and this is a preview of the idea.

```sql
SELECT
  COUNT(*) AS row_count,
  COUNT(DISTINCT ticket_id) AS distinct_tickets,
  COUNT(*) - COUNT(customer_email) AS missing_email,
  COUNT(*) FILTER (WHERE status ILIKE 'closed' AND closed_at IS NULL) AS closed_without_time,
  COUNT(*) FILTER (WHERE status ILIKE 'open' AND closed_at IS NOT NULL) AS open_with_close_time
FROM tickets_raw;
```

If `row_count` is bigger than `distinct_tickets`, you have a uniqueness conversation. If `missing_email` is high, you have a completeness one, and if open tickets have close times, you have an accuracy or process bug. The query does not fix anything, it only assigns names, and that is the win.

In Python, the same idea follows the profiling habits from [the Python for analytics series](https://analyticsmadesimple.com/series/python/): count nulls, count values, and look for duplicates before you change anything.

```python
import pandas as pd

df = pd.read_csv("tickets_raw.csv")
print("rows", len(df))
print("distinct ticket_id", df["ticket_id"].nunique())
print("null email", df["customer_email"].isna().sum())
print(df["status"].value_counts(dropna=False))
print(df["region"].value_counts(dropna=False))
print("dup ticket rows", df.duplicated(subset=["ticket_id"]).sum())
```

---

Full explanation: [What does bad data mean? How to name the problem so you can fix it](https://analyticsmadesimple.com/tutorials/what-bad-data-actually-means/)
