# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to use retries and sensors in Apache Airflow, and when to skip Airflow (https://analyticsmadesimple.com/tutorials/airflow-hello-retries-sensors/)
# License: MIT

from airflow.sensors.filesystem import FileSensor

wait_for_orders = FileSensor(
    task_id="wait_for_orders_file",
    filepath="/data/incoming/orders_{{ ds }}.csv",
    poke_interval=60,   # seconds between checks
    timeout=60 * 60 * 2,  # fail after 2 hours
    mode="reschedule",  # free the worker between pokes when supported
)
