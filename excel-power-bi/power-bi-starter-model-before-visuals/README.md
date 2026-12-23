# Power BI for beginners: build the data model before the charts

> Companion code for [Power BI for beginners: build the data model before the charts](https://analyticsmadesimple.com/tutorials/power-bi-starter-model-before-visuals/) on Analytics Made Simple.

## Files

- [`measures.dax`](./measures.dax)

## How to run

Paste each measure into Power BI Desktop with **New measure**.

## A tiny DAX preview (optional now)

Even this early, one explicit measure beats the silent column defaults.

```dax
Net Revenue =
SUM ( fact_order_lines[net_amount] )
```

This defines one Power BI measure, Net Revenue, that adds up the net amount column. Using a named measure instead of the column's default sum means every chart uses the same, explicit calculation.

---

Full explanation: [Power BI for beginners: build the data model before the charts](https://analyticsmadesimple.com/tutorials/power-bi-starter-model-before-visuals/)
