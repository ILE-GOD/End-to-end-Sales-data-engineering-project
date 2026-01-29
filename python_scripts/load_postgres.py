import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://postgres:postgres@postgres:5432/airflow")

df = pd.read_csv("/opt/airflow/data/clean_sales_data.csv")

df.to_sql("raw_sales", engine, if_exists="replace", index=False)
