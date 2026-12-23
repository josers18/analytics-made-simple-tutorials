# When maps and location data actually help your analysis

> Companion code for [When maps and location data actually help your analysis](https://analyticsmadesimple.com/tutorials/when-geospatial-analysis-helps/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Worked example: store coverage sketch

Then you roll the results up by grid cell.

```sql
SELECT
  grid_cell_id,
  COUNT(*) AS orders,
  AVG(CASE WHEN is_covered THEN 1.0 ELSE 0.0 END) AS coverage_rate
FROM order_coverage
GROUP BY grid_cell_id
HAVING COUNT(*) >= 5;
```

The output for leadership is not a constellation of home dots. It is a table of under-covered cells with order volume, plus an internal map of cells and not of people. Your decision language becomes something like "Cells A12 and B7 have high demand and coverage under 40%, so walk those blocks before approving store six." That is geo helping.

---

Full explanation: [When maps and location data actually help your analysis](https://analyticsmadesimple.com/tutorials/when-geospatial-analysis-helps/)
