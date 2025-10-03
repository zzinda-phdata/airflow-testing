from datetime import datetime

from airflow.models import DAG
from airflow.providers.dbt.cloud.operators.dbt import DbtCloudRunJobOperator

import os

DEFAULT_ARGS = {
    "dbt_cloud_conn_id": "dbt_cloud",
    "account_id": 17878,
}

with DAG(
    dag_id="dbt_cloud_run_job",
    default_args=DEFAULT_ARGS,
    start_date=datetime(2021, 1, 1),
    schedule_interval=None,
    catchup=False,
) as dag:

    trigger_dbt_cloud_job_run = DbtCloudRunJobOperator(
        task_id="trigger_dbt_cloud_job_run",
        job_id=879111,
        check_interval=10,
        timeout=300,
        retry_from_failure=True,
    )

    trigger_dbt_cloud_job_run