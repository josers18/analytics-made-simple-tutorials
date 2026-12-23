# When to Skip Automation Platforms: The Case for Vanilla Scripts, Cron, and Spreadsheets

> Companion code for [When to Skip Automation Platforms: The Case for Vanilla Scripts, Cron, and Spreadsheets](https://analyticsmadesimple.com/tutorials/when-to-skip-automation-platforms-vanilla-scripts-cron-spreadsheets/) on Analytics Made Simple.

## Files

- [`sync_inventory.py`](./sync_inventory.py)
- [`queries.sql`](./queries.sql)

## How to run

- `sync_inventory.py` needs the `psycopg2` library.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## A worked example: a nightly inventory sync

A short Python script does the same job differently. It downloads the whole export in one request and writes every row to the database in one transaction, a group of changes that either all succeed or all fail:

```python
# sync_inventory.py: one bulk database write instead of one call per item
import os, requests, psycopg2
from psycopg2.extras import execute_values

API_URL = "https://warehouse.example.com/api/v1/inventory/export"
API_TOKEN = os.environ["WAREHOUSE_API_TOKEN"]
DB_URL = os.environ["DATABASE_URL"]

def fetch_and_sync():
    headers = {"Authorization": f"Bearer {API_TOKEN}"}

    # 1. Download the full export in one request
    with requests.get(API_URL, headers=headers, timeout=60) as r:
        r.raise_for_status()
        items = r.json().get("items", [])

    # 2. Turn each item into a row, marking out-of-stock items
    updates = [
        (item["sku"], item["quantity"], item["warehouse_id"], "OUT_OF_STOCK" if item["quantity"] == 0 else "IN_STOCK")
        for item in items
    ]

    # 3. Insert or update all rows in one transaction
    query = '''
        INSERT INTO inventory (sku, quantity, warehouse_id, status)
        VALUES %s
        ON CONFLICT (sku) DO UPDATE
        SET quantity = EXCLUDED.quantity,
            status = EXCLUDED.status,
            updated_at = NOW();
    '''

    with psycopg2.connect(DB_URL) as conn:
        with conn.cursor() as cur:
            execute_values(cur, query, updates, page_size=5000)
            conn.commit()

    print(f"Successfully synchronized {len(updates)} items in a single transaction.")

if __name__ == "__main__":
    fetch_and_sync()
```

The script writes to an inventory table like the one below. The sku column must be unique, because `ON CONFLICT (sku)` uses it to decide whether to insert a new row or update an existing one. Create the table once before the first run:

```sql
CREATE TABLE inventory (
    sku          TEXT PRIMARY KEY,
    quantity     INTEGER NOT NULL,
    warehouse_id TEXT NOT NULL,
    status       TEXT NOT NULL,
    updated_at   TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

In plain words: it reads the warehouse key and the database address from environment variables, the server settings where secrets are kept. It downloads the export, turns each item into a row, and marks it out of stock if the quantity is zero. Then it inserts or updates all rows at once with `execute_values`, sending them in groups of 5,000. Note that it holds the whole export in memory, which is fine for most catalogs. For a much larger one, you would read and write in pages.

---

Full explanation: [When to Skip Automation Platforms: The Case for Vanilla Scripts, Cron, and Spreadsheets](https://analyticsmadesimple.com/tutorials/when-to-skip-automation-platforms-vanilla-scripts-cron-spreadsheets/)
