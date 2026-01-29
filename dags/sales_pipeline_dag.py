from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import subprocess
import os

# Define the dbt path
DBT_PATH = "/opt/airflow/dbt_sales"

def run_clean_script():
    # We call the script using the full system path
    # This works as long as your volume is mounted
    script_path = "/opt/airflow/python_scripts/clean_sales.py"
    exec(open(script_path).read())

def run_load_script():
    script_path = "/opt/airflow/python_scripts/load_postgres.py"
    exec(open(script_path).read())

with DAG(
    dag_id="sales_pipeline_v1",
    schedule_interval="@daily",
    start_date=datetime(2026, 1, 1),
    catchup=False
) as dag:

    clean = PythonOperator(
        task_id="clean_csv",
        python_callable=run_clean_script
    )

    load = PythonOperator(
        task_id="load_postgres",
        python_callable=run_load_script
    )

    dbt_run = PythonOperator(
        task_id="dbt_run",
        python_callable=lambda: subprocess.run(
            "/home/airflow/.local/bin/dbt run --profiles-dir .", 
            shell=True,
            cwd=DBT_PATH,
            check=True
        ),
        do_xcom_push=False
    )

    clean >> load >> dbt_run