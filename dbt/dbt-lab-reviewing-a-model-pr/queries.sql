-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to review changes to dbt data models before they go live (https://analyticsmadesimple.com/tutorials/dbt-lab-reviewing-a-model-pr/)
-- License: MIT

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

-- row count vs stg_orders after same filters
select count(*) from marts_daily_revenue;
select count(*) from stg_orders where status not in ('canceled','test');

-- total revenue vs finance extract for 2026-09-01 to 2026-09-07
select sum(revenue) from marts_daily_revenue
where order_date between '2026-09-01' and '2026-09-07';
