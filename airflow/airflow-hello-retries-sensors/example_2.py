# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to use retries and sensors in Apache Airflow, and when to skip Airflow (https://analyticsmadesimple.com/tutorials/airflow-hello-retries-sensors/)
# License: MIT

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
