import pandas as pd

df = pd.read_csv("/opt/airflow/data/raw_sales_data.csv")

df = df.drop_duplicates()

text_cols = ["customer_name", "product", "category", "country"]
for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.title()

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce").dt.date
df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")

df = df.dropna(subset=["order_id", "order_date"])
df["quantity"] = df["quantity"].fillna(0)
df["unit_price"] = df["unit_price"].fillna(0)

df.to_csv("/opt/airflow/data/clean_sales_data.csv", index=False)
