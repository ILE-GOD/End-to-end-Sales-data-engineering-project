FROM apache/airflow:2.8.1

USER root

COPY requirements.txt .

USER airflow

RUN pip install -r requirements.txt
RUN pip install dbt-postgres

