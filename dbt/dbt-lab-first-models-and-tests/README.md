# How to build and test your first data models with dbt, a SQL tool

> Companion code for [How to build and test your first data models with dbt, a SQL tool](https://analyticsmadesimple.com/tutorials/dbt-lab-first-models-and-tests/) on Analytics Made Simple.

## Files

- [`queries.sql`](./queries.sql)
- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

`queries.sql` holds the SQL from the post in order. Run it one statement at a time in the database the post uses; some statements expect tables from your own setup.

## Staging model anatomy

A staging model is usually a single `SELECT` from a raw source table, with renamed columns and corrected data types. Here is an example for orders:

```sql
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
```

The query is written as a chain of named steps, called common table expressions (CTEs), because they are easier to read. The step named `source` isolates the raw pull. The step named `renamed` is the clean version that the rest of your project will use. Avoid letting `SELECT *` leave the model when you can list the columns, because named columns make a schema change (a change to a table's columns) show up in code review.

## Marts with ref()

A mart is a finished table built for people to analyze. The call `ref('model_name')` tells dbt to build things in the right order and to point at the correct schema (the folder inside the warehouse) for whichever environment you are in. If `ref` can do the job, never hardcode a name like `analytics.stg_jaffle_shop__orders` inside a mart.

```sql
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
```

The grain sentence for this mart is "one row per order, enriched with current customer attributes." Customer details can change over time. If you need the history of those changes, that is a later design, using snapshots or what analysts call slowly changing dimensions (SCD). Do not pretend a simple left join solved history when it did not.

## Commands you will actually use

The exact flags change over time, but the ideas stay stable. These are the typical lab commands:

```bash
# build one model and its parents
dbt run --select stg_jaffle_shop__orders+

# run tests for a model
dbt test --select fct_orders

# run model then tests in one breath (common in CI)
dbt build --select fct_orders+

# see the graph and docs locally
dbt docs generate
dbt docs serve
```

Selection syntax matters because it decides how much gets run. `model+` means the model and everything downstream of it, and `+model` means the model and everything upstream. In a pull request, select the smallest set that proves your change. On the main branch, the automated checks (often called CI, for continuous integration) should run the whole project or a wider set of your most important marts.

## Step 2: staging customers

```sql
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
```

This dbt model reads the raw customers table, renames its columns to clear names such as customer_id, and builds a full name from the first and last names. Doing the renaming once, in this staging step, means every later model can use the same clean names.

## Step 6: build and read the result

After the tests turn green, run a quick sanity query:

```sql
select order_status, count(*) as orders
from {{ ref('fct_orders') }}
group by 1
order by 2 desc;
```

This quick query counts the orders in the finished table by status, from the most common to the least. If a status you did not expect shows up, or the counts look far off from what you know, the model needs another look before anyone uses it.

---

Full explanation: [How to build and test your first data models with dbt, a SQL tool](https://analyticsmadesimple.com/tutorials/dbt-lab-first-models-and-tests/)
