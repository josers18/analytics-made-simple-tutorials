# How to use retries and sensors in Apache Airflow, and when to skip Airflow

> Companion code for [How to use retries and sensors in Apache Airflow, and when to skip Airflow](https://analyticsmadesimple.com/tutorials/airflow-hello-retries-sensors/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)

## How to run

- `example_1.py` needs the `airflow` library.
- `example_2.py` needs the `airflow` library.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Sensors: waiting as a first-class station

Here is the classic example, which does not start the load until yesterday’s extract file exists. The imports below use the Airflow 2 paths. In Airflow 3, the file sensor lives in the standard provider package, so newer code imports it from `airflow.providers.standard.sensors.filesystem`, as [the Airflow docs](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/sensors/file.html) show.

```python
from airflow.sensors.filesystem import FileSensor

wait_for_orders = FileSensor(
    task_id="wait_for_orders_file",
    filepath="/data/incoming/orders_{{ ds }}.csv",
    poke_interval=60,   # seconds between checks
    timeout=60 * 60 * 2,  # fail after 2 hours
    mode="reschedule",  # free the worker between pokes when supported
)
```

The table below lists the key settings.

## A worked example: an orders pipeline with a late file

Here is the business rule. The finished orders table must be ready by 08:00 local time. The extract usually lands by 05:30, although vendor delays sometimes push it to 07:00. After 07:30 waiting is pointless, because finance will switch to its fallback process.

```python
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.sensors.filesystem import FileSensor

default_args = {
    "owner": "analytics",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="orders_rail_with_sensor",
    default_args=default_args,
    schedule="0 5 * * *",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["orders", "sensor"],
) as dag:

    wait_for_file = FileSensor(
        task_id="wait_for_orders_file",
        filepath="/data/incoming/orders_{{ ds }}.csv",
        poke_interval=120,
        timeout=60 * 90,  # 90 minutes after the DAG starts
        mode="reschedule",
    )

    load_staging = BashOperator(
        task_id="load_staging",
        bash_command="python /opt/jobs/load_orders.py --date {{ ds }}",
        retries=2,  # warehouse blips only
    )

    run_dbt = BashOperator(
        task_id="run_dbt",
        bash_command="cd /opt/dbt && dbt build --select tag:orders",
        retries=1,
    )

    quality_gate = BashOperator(
        task_id="quality_gate",
        bash_command="python /opt/jobs/check_orders_counts.py --date {{ ds }}",
        retries=0,  # a bad count is not transient
    )

    notify = BashOperator(
        task_id="notify_success",
        bash_command="echo 'orders ready {{ ds }}'",
    )

    wait_for_file >> load_staging >> run_dbt >> quality_gate >> notify
```

Notice how the responsibilities are split on purpose.

---

Full explanation: [How to use retries and sensors in Apache Airflow, and when to skip Airflow](https://analyticsmadesimple.com/tutorials/airflow-hello-retries-sensors/)
