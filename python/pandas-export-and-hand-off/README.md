# How to export pandas results and hand them off so others can use them

> Companion code for [How to export pandas results and hand them off so others can use them](https://analyticsmadesimple.com/tutorials/pandas-export-and-hand-off/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)
- [`example_3.py`](./example_3.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## CSV: still the universal adapter

CSV is imperfect, but it's everywhere. A partner can open it without installing anything from your stack. Use it on purpose, choosing each option deliberately instead of accepting whatever pandas assumes by default.

```python
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

# Assume clean_df came from your Part 8 pipeline
clean_df = pd.DataFrame(
    {
        "order_id": [101, 102, 103],
        "customer_id": ["1", "2", "2"],
        "order_date": pd.to_datetime(["2024-06-01", "2024-06-15", "2024-06-20"]),
        "amount": [40.0, 12.5, 30.0],
        "region": ["East", pd.NA, "West"],
    }
)

out_dir = Path("outputs")
out_dir.mkdir(exist_ok=True)

csv_path = out_dir / "orders_clean_2024-06-30.csv"

# Good defaults for analytics handoffs
clean_df.to_csv(
    csv_path,
    index=False,           # avoid a mystery index column
    encoding="utf-8",      # play nice across locales
    date_format="%Y-%m-%d",
    na_rep="",             # or "NULL" if your warehouse load prefers a token
)

print("wrote", csv_path, "rows", len(clean_df))
```

**Example output:**

## Metadata beside the file

A clean CSV without any context turns into a rumor: everyone has an opinion about what a row means, and no one can check. Ship a small companion note next to the file. JSON (a plain-text format for structured data) is easy to generate automatically, and Markdown (plain text with simple marks for headings and lists) is easy for a person to read, so pick one format and stay consistent across your exports.

```python
meta = {
    "dataset": "orders_clean",
    "as_of": "2024-06-30",
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "grain": "one row per order",
    "filters": [
        "dropped rows missing order_id, customer_id, order_date, or amount",
        "excluded spreadsheet total rows",
    ],
    "columns": {
        "order_id": "unique order identifier (string-safe)",
        "customer_id": "customer key as text to preserve leading zeros",
        "order_date": "order date, UTC calendar day, ISO format in CSV",
        "amount": "order amount in USD, null if unknown (not zero-filled)",
        "region": "sales region; null means unknown (not 'Other')",
    },
    "row_count": int(len(clean_df)),
    "source_pipeline": "run_pipeline() in analyze_orders.py",
    "contact": "analytics-team@example.com",
}

meta_path = out_dir / "orders_clean_2024-06-30.meta.json"
meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
print("wrote", meta_path)
```

That small file answers the questions a dashboard (a screen of charts that updates on its own) can't: what one row means, what got excluded, when the numbers were pulled, and who to ask if something looks wrong. Paste a shortened version into the pull request, ticket, or Slack thread when you deliver the work. The person who reopens this file in six months is also someone you're delivering to, and that person is often you.

## Parquet in plain language

Parquet is a binary file format built for analytics work, arranged by column instead of by row. It keeps each column's data type much more faithfully than CSV does, whether a field is text, a whole number, or a decimal. It also compresses well and plays nicely with tools like DuckDB, Spark, and cloud data warehouses. For files that stay inside a data team, Parquet often beats CSV.

```python
# Requires pyarrow or fastparquet installed in the environment
parquet_path = out_dir / "orders_clean_2024-06-30.parquet"
clean_df.to_parquet(parquet_path, index=False)
print("wrote", parquet_path)

# Round-trip check
back = pd.read_parquet(parquet_path)
print(back.dtypes)
```

This saves the cleaned table as a Parquet file, a compact format that keeps each column's type, and then reads it back and prints the column types. The read-back is a quick check that dates and numbers survived the trip.

---

Full explanation: [How to export pandas results and hand them off so others can use them](https://analyticsmadesimple.com/tutorials/pandas-export-and-hand-off/)
