# How to remove duplicate customer records without losing their history

> Companion code for [How to remove duplicate customer records without losing their history](https://analyticsmadesimple.com/tutorials/deduping-without-destroying-history/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)
- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Lineage: the merge record you actually need

A simple bridge table, which is just a small lookup table that links old IDs to new ones, beats a heroic one-off `UPDATE` that you cannot reverse.

```sql
-- Conceptual lineage table
-- customer_id_map
-- survivor_customer_id | source_customer_id | match_rule | confidence | valid_from | valid_to

SELECT
  survivor_customer_id,
  source_customer_id,
  match_rule,
  confidence,
  valid_from,
  valid_to
FROM customer_id_map
WHERE source_customer_id = 88421;
```

Here is what that query (a written request for data from a database) returns, shown as an image.

When an order still carries an old `customer_id`, you resolve it through the map.

```sql
SELECT
  o.order_id,
  o.amount,
  COALESCE(m.survivor_customer_id, o.customer_id) AS customer_id_resolved
FROM orders o
LEFT JOIN customer_id_map m
  ON o.customer_id = m.source_customer_id
 AND m.valid_to IS NULL;
```

Now uniqueness at the person level does not require rewriting every historical fact in place on day one. You can migrate carefully, and you can show your work.

## Find exact-key collisions

An exact email match says that contacts 101 and 204 are strong merge candidates. Contact 309 uses a plus-address variant, which may be the same person or may not. Do not automatically merge 309 without a rule you can defend.

```sql
SELECT
  lower(trim(email)) AS email_norm,
  COUNT(*) AS n_contacts,
  ARRAY_AGG(crm_id ORDER BY created_at) AS crm_ids
FROM crm_contacts
GROUP BY 1
HAVING COUNT(*) > 1;
```

Here is the output of that query.

## Stage a survivor policy

Policies should be explicit. Examples include earliest created wins, most complete profile wins, highest lifetime value wins, or manual review above a threshold. Document the policy in the map's `match_rule` column.

```sql
WITH ranked AS (
  SELECT
    crm_id,
    lower(trim(email)) AS email_norm,
    created_at,
    ROW_NUMBER() OVER (
      PARTITION BY lower(trim(email))
      ORDER BY created_at ASC, crm_id ASC
    ) AS rn
  FROM crm_contacts
)
SELECT
  email_norm,
  MAX(crm_id) FILTER (WHERE rn = 1) AS survivor_crm_id,
  ARRAY_AGG(crm_id) FILTER (WHERE rn > 1) AS merge_candidates
FROM ranked
GROUP BY email_norm
HAVING COUNT(*) > 1;
```

In Python, the same idea works before you touch production-like tables.

```python
import pandas as pd

contacts = pd.DataFrame(
    {
        "crm_id": [101, 204, 309],
        "email": ["alex@example.com", "alex@example.com", "alex+work@example.com"],
        "created_at": pd.to_datetime(["2024-01-05", "2025-11-02", "2025-12-01"]),
    }
)
contacts["email_norm"] = contacts["email"].str.lower().str.strip()

# Exact email candidates only
dup_emails = contacts.groupby("email_norm").filter(lambda g: len(g) > 1)
survivors = (
    contacts.sort_values(["email_norm", "created_at", "crm_id"])
    .groupby("email_norm", as_index=False)
    .first()[["email_norm", "crm_id"]]
    .rename(columns={"crm_id": "survivor_crm_id"})
)
merged = contacts.merge(survivors, on="email_norm")
merged["is_survivor"] = merged["crm_id"] == merged["survivor_crm_id"]
print(merged)
```

This Python code builds three sample contact records, makes a cleaned copy of each email in lowercase without spaces, and finds emails that appear more than once. For each repeated email it keeps the oldest record as the one to keep, which is the same rule as the SQL version above.

## Validate before you merge

Before writing the map, compute impact metrics on a staging copy. Check these four things.

```sql
-- Revenue should not disappear when resolving ids
WITH resolved AS (
  SELECT
    o.order_id,
    o.amount,
    COALESCE(m.survivor_crm_id, o.crm_id) AS crm_id_resolved
  FROM orders o
  LEFT JOIN staged_customer_map m
    ON o.crm_id = m.source_crm_id
)
SELECT
  (SELECT SUM(amount) FROM orders) AS revenue_before,
  (SELECT SUM(amount) FROM resolved) AS revenue_after,
  (SELECT COUNT(DISTINCT crm_id) FROM orders) AS customers_before_keys,
  (SELECT COUNT(DISTINCT crm_id_resolved) FROM resolved) AS customers_after_resolve;
```

If the revenue after diverges from the revenue before, you dropped or double-counted something, so stop. If customer counts barely move but you expected a big cleanup, your match rule may be too timid. If customer counts collapse by half, your match rule may be matching on last name alone. Both results are useful alarms.

---

Full explanation: [How to remove duplicate customer records without losing their history](https://analyticsmadesimple.com/tutorials/deduping-without-destroying-history/)
