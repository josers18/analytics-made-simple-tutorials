# Power BI for beginners: how to write measures that answer your question

> Companion code for [Power BI for beginners: how to write measures that answer your question](https://analyticsmadesimple.com/tutorials/power-bi-starter-measures/) on Analytics Made Simple.

## Files

- [`measures_1.dax`](./measures_1.dax)
- [`measures_2.dax`](./measures_2.dax)
- [`measures_3.dax`](./measures_3.dax)
- [`measures_4.dax`](./measures_4.dax)
- [`measures_5.dax`](./measures_5.dax)
- [`measures_6.dax`](./measures_6.dax)
- [`measures_7.dax`](./measures_7.dax)
- [`snippet.txt`](./snippet.txt)

## How to run

Paste each measure into Power BI Desktop with **New measure**.

Paste each line or block where the post says to.

## 1. Simple aggregation

If finance and sales disagree about what "revenue" means, do not encode the fight in three silent measures with similar names. Bring the conflict into the open, pick a definition for this report, and label it. Link to your company's metric owner when you have one. Analytics Made Simple treats metrics as contracts for exactly this reason, and the series on [metrics that matter](https://analyticsmadesimple.com/series/metrics/) explains why.

```dax
Net Revenue =
SUM ( fact_order_lines[net_amount] )
```

Use this when the column in your fact table (the table of events, such as order lines) already matches the business rule. Format the result as currency.

## 2. Distinct count for entities

Use this when the column in your fact table (the table of events, such as order lines) already matches the business rule. Format the result as currency.

```dax
Orders =
DISTINCTCOUNT ( fact_order_lines[order_id] )
```

Counting rows counts lines, but counting distinct `order_id` counts orders. Say the grain out loud every time you choose, where grain means what one row stands for.

## 3. Safe ratios

Counting rows counts lines, but counting distinct `order_id` counts orders. Say the grain out loud every time you choose, where grain means what one row stands for.

```dax
Avg Order Value =
DIVIDE ( [Net Revenue], [Orders] )
```

`DIVIDE` avoids the error you get from dividing by zero. Prefer it over the `/` operator for any ratio that can land on an empty filter.

## 4. CALCULATE to shift the question

`DIVIDE` avoids the error you get from dividing by zero. Prefer it over the `/` operator for any ratio that can land on an empty filter.

```dax
Net Revenue Stationery =
CALCULATE (
    [Net Revenue],
    dim_product[category] = "Stationery"
)
```

`CALCULATE` changes the filter context first and then works out the expression. You can add filters, remove filters, or swap which relationship is used. A readable `CALCULATE` beats nested cleverness. If a measure needs a paragraph of comments to explain it, split it into smaller intermediate measures.

## 5. Time intelligence with a real date table

`CALCULATE` changes the filter context first and then works out the expression. You can add filters, remove filters, or swap which relationship is used. A readable `CALCULATE` beats nested cleverness. If a measure needs a paragraph of comments to explain it, split it into smaller intermediate measures.

```dax
Net Revenue Prior Year =
CALCULATE (
    [Net Revenue],
    SAMEPERIODLASTYEAR ( dim_date[date] )
)
```

This Power BI measure shows net revenue for the same period one year earlier, using the date table to shift the dates. It only works with a proper date table, which is why the section asks for one first.

## The measure set

Reuse the toy model from the earlier post: `fact_order_lines`, `dim_date`, `dim_customer`, and `dim_product`. The business questions for this page are:

```dax
Net Revenue =
SUM ( fact_order_lines[net_amount] )

Units =
SUM ( fact_order_lines[quantity] )

Orders =
DISTINCTCOUNT ( fact_order_lines[order_id] )

Avg Order Value =
DIVIDE ( [Net Revenue], [Orders] )

Net Revenue Stationery =
CALCULATE (
    [Net Revenue],
    dim_product[category] = "Stationery"
)

Stationery Revenue Share =
DIVIDE ( [Net Revenue Stationery], [Net Revenue] )
```

On the toy data from the earlier post, with no filters, Net Revenue is 145, Orders is 2, Avg Order Value is 72.5, and the Stationery share is 100% because both products are Stationery. That last result is intentional. Your test page should make "boring correct" numbers easy to see before you add messy categories.

## When the question needs USERELATIONSHIP

Suppose the fact table also has `ship_date_key`, with an inactive relationship to `dim_date`. Revenue by ship month is a different question from revenue by order month, so you need to tell the measure to use the other relationship.

```dax
Net Revenue by Ship Date =
CALCULATE (
    [Net Revenue],
    USERELATIONSHIP ( fact_order_lines[ship_date_key], dim_date[date_key] )
)
```

Label the measure so nobody mistakes it for the default, and put a note on the page: "Uses ship date, not order date." Silent swaps of which date is used are how finance and operations end up arguing over two different totals.

## Variables make DAX readable

As measures grow, `VAR` and `RETURN` keep the intent visible:

```text
Avg Order Value =
VAR Revenue = [Net Revenue]
VAR OrderCount = [Orders]
RETURN
    DIVIDE ( Revenue, OrderCount )
```

This measure works out average order value by storing net revenue and the order count in two named variables and then dividing one by the other. DIVIDE returns a blank instead of an error when there are no orders, and the named variables make the formula easy to read.

---

Full explanation: [Power BI for beginners: how to write measures that answer your question](https://analyticsmadesimple.com/tutorials/power-bi-starter-measures/)
