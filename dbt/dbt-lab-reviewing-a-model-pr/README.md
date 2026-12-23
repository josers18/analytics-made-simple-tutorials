# How to review changes to dbt data models before they go live

> Companion code for [How to review changes to dbt data models before they go live](https://analyticsmadesimple.com/tutorials/dbt-lab-reviewing-a-model-pr/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)

## How to run

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Safer after (still simplified)

A careful reviewer spots these problems within a minute.

```sql
-- models/marts/marts_daily_revenue.sql
-- Grain: one row per order_id
with orders as (
  select
    order_id,
    order_date,
    customer_id,
    amount as revenue
  from {{ ref('stg_orders') }}
  where status not in ('canceled', 'test')
),
promo_once as (
  select
    customer_id,
    order_date,
    max(campaign_id) as campaign_id
  from {{ ref('stg_promotions') }}
  group by 1, 2
)
select
  o.order_id,
  o.order_date,
  o.customer_id,
  o.revenue,
  p.campaign_id
from orders o
left join promo_once p
  on o.customer_id = p.customer_id
 and o.order_date = p.order_date
```

This is still not perfect, because keeping the highest campaign id is a product choice. But the grain is preserved and the join key is deliberate. Reviewer comments should push that choice into the PR description, for example: “When several campaigns touch a day, we keep the highest id for now, and we will open a follow-up for multi-touch attribution.”

## YAML and validation the PR should include

The validation notes in the PR description might look like this:

```sql
-- row count vs stg_orders after same filters
select count(*) from marts_daily_revenue;
select count(*) from stg_orders where status not in ('canceled','test');

-- total revenue vs finance extract for 2026-09-01 to 2026-09-07
select sum(revenue) from marts_daily_revenue
where order_date between '2026-09-01' and '2026-09-07';
```

These queries compare the new table with its source: the first two row counts should match once canceled and test orders are removed, and the revenue total for one week should match Finance's extract. Putting them in the review notes lets the reviewer rerun the same checks.

---

Full explanation: [How to review changes to dbt data models before they go live](https://analyticsmadesimple.com/tutorials/dbt-lab-reviewing-a-model-pr/)
