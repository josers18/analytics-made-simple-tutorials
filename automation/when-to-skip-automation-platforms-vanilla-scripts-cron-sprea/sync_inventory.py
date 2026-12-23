# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: When to Skip Automation Platforms: The Case for Vanilla Scripts, Cron, and Spreadsheets (https://analyticsmadesimple.com/tutorials/when-to-skip-automation-platforms-vanilla-scripts-cron-spreadsheets/)
# License: MIT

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
