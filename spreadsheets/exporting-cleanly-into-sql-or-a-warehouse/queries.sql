-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to export spreadsheet data cleanly into SQL or a data warehouse (https://analyticsmadesimple.com/tutorials/exporting-cleanly-into-sql-or-a-warehouse/)
-- License: MIT

-- After load, sanity checks beat optimism
SELECT COUNT(*) AS n, COUNT(DISTINCT order_id) AS orders
FROM staging.orders_csv;
-- n should equal orders if order_id is unique
