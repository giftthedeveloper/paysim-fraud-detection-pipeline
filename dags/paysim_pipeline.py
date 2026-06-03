from datetime import datetime
from ingest import check_db_connection, load_transactions
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="paysim_pipeline",
    schedule_interval="@daily",
    start_date=datetime(2026, 4, 1),
) as dag:

    check_db_connection_task = PythonOperator(
        task_id="check_db_connection",
        python_callable=check_db_connection
    )

    load_transactions_task = PythonOperator(
        task_id="load_transactions",
        python_callable=load_transactions
    )

    


    check_db_connection_task >> load_transactions_task
