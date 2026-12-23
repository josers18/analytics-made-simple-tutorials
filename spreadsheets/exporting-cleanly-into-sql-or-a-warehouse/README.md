# How to export spreadsheet data cleanly into SQL or a data warehouse

> Companion code for [How to export spreadsheet data cleanly into SQL or a data warehouse](https://analyticsmadesimple.com/tutorials/exporting-cleanly-into-sql-or-a-warehouse/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Toward SQL

Once your exports are boring, loading them into SQL becomes routine. The [SQL series](https://analyticsmadesimple.com/series/sql/) assumes your inputs have a clear meaning for one row and consistent types, so your export habits are the on-ramp. The check below runs right after a load and confirms that nothing was duplicated.

```sql
-- After load, sanity checks beat optimism
SELECT COUNT(*) AS n, COUNT(DISTINCT order_id) AS orders
FROM staging.orders_csv;
-- n should equal orders if order_id is unique
```

If the two numbers differ, some order appears more than once, and you should find out why before anyone builds a report on it.

---

Full explanation: [How to export spreadsheet data cleanly into SQL or a data warehouse](https://analyticsmadesimple.com/tutorials/exporting-cleanly-into-sql-or-a-warehouse/)
