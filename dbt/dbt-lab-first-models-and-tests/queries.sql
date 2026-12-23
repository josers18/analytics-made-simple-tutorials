-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: How to build and test your first data models with dbt, a SQL tool (https://analyticsmadesimple.com/tutorials/dbt-lab-first-models-and-tests/)
-- License: MIT

-- models/staging/jaffle_shop/stg_jaffle_shop__orders.sql
with source as (
    select * from {{ source('jaffle_shop', 'orders') }}
),

renamed as (
    select
        id as order_id,
        user_id as customer_id,
        order_date::date as order_date,
        status as order_status,
        _etl_loaded_at as loaded_at
    from source
)

select * from renamed

-- models/marts/core/fct_orders.sql
with orders as (
    select * from {{ ref('stg_jaffle_shop__orders') }}
),

customers as (
    select * from {{ ref('stg_jaffle_shop__customers') }}
),

joined as (
    select
        orders.order_id,
        orders.order_date,
        orders.order_status,
        orders.customer_id,
        customers.customer_name,
        customers.customer_email
    from orders
    left join customers
        on orders.customer_id = customers.customer_id
)

select * from joined

with source as (
    select * from {{ source('jaffle_shop', 'customers') }}
),

renamed as (
    select
        id as customer_id,
        first_name,
        last_name,
        first_name || ' ' || last_name as customer_name,
        email as customer_email
    from source
)

select * from renamed

select order_status, count(*) as orders
from {{ ref('fct_orders') }}
group by 1
order by 2 desc;
