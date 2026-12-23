# Apache Airflow tutorial: build your first data pipeline (DAG)

> Companion code for [Apache Airflow tutorial: build your first data pipeline (DAG)](https://analyticsmadesimple.com/tutorials/airflow-hello-first-dag/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

- `example.py` needs the `airflow` library.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A minimal first DAG (read-along)

Below is a teaching sketch, and you should not copy it into production as is. Names and imports vary slightly by Airflow version, so the shape is what matters: default settings, a DAG block, tasks, and then dependencies. In Airflow 3, the Bash and empty operators live in the standard provider package, so newer code imports them from `airflow.providers.standard.operators`, as [the Airflow docs](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/operators/bash.html) show.

```python
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator

default_args = {
    "owner": "analytics",
    "depends_on_past": False,
    "email_on_failure": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="hello_orders_rail",
    default_args=default_args,
    description="Ticket rail: extract check -> stage -> dbt -> test gate -> notify",
    schedule="0 6 * * *",  # 06:00 UTC daily; set timezone policy with your team
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["hello", "orders"],
) as dag:

    start = EmptyOperator(task_id="start")

    check_extract = BashOperator(
        task_id="check_extract",
        bash_command="test -f /data/incoming/orders_{{ ds }}.csv",
    )

    load_staging = BashOperator(
        task_id="load_staging",
        bash_command="python /opt/jobs/load_orders.py --date {{ ds }}",
    )

    run_dbt = BashOperator(
        task_id="run_dbt",
        bash_command="cd /opt/dbt && dbt build --select tag:orders",
    )

    quality_gate = BashOperator(
        task_id="quality_gate",
        bash_command="python /opt/jobs/check_orders_counts.py --date {{ ds }}",
    )

    notify = BashOperator(
        task_id="notify_success",
        bash_command="echo 'orders rail ok for {{ ds }}'",
    )

    end = EmptyOperator(task_id="end")

    start >> check_extract >> load_staging >> run_dbt >> quality_gate >> notify >> end
```

Read the code as a ticket rail, one line at a time.

---

Full explanation: [Apache Airflow tutorial: build your first data pipeline (DAG)](https://analyticsmadesimple.com/tutorials/airflow-hello-first-dag/)
