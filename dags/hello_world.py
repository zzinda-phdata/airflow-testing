from airflow import DAG
from datetime import datetime, timedelta
from airflow.utils.dates import days_ago
from airflow.operators.bash_operator import BashOperator

default_args = {
    'owner': 'BIG_DATA_FUSION_RED',
    'depends_on_past': False,
    'email': ['test@yourdomain.com'], # this won't actually work until we get SMTP host details added to webserver
    'email_on_failure': False,
    'email_on_retry': False
}

DAG_ID = "my_hello_world_dag"

dag = DAG(
    dag_id=DAG_ID,
    default_args=default_args,
    description='Scheduled Apache Airflow DAG',
    schedule_interval='0 12 1 * *', # job would run at noon on the first of the month
    start_date=days_ago(31), # this is not likely your desired behavior with a real dag, but works for this test dag
    catchup = True, # same as above, you may want this set to false 
    tags=['my_first_tag','my_second_tag'],
)


say_hello = BashOperator(
        task_id='say_hello',
        bash_command="echo hello" ,
        dag=dag
    )

say_goodbye = BashOperator(
        task_id='say_goodbye',
        bash_command="echo goodbye",
        dag=dag
    )

say_hello >> say_goodbye