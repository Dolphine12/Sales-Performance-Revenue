import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy import create_engine, text

from sqlalchemy import text
from dotenv import load_dotenv
import os

load_dotenv()
# DB credentials
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST= os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME= os.getenv("DB_NAME")

engine  = create_engine(
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}",
    future=True
)
with engine.begin() as connection:
    connection.execute(text("SET FOREIGN_KEY_CHECKS = 0"))
    connection.execute(text("TRUNCATE TABLE fact_sales"))
    connection.execute(text("TRUNCATE TABLE dim_products"))
    connection.execute(text("TRUNCATE TABLE dim_customers"))
    connection.execute(text("TRUNCATE TABLE dim_ship_mode"))
    connection.execute(text("TRUNCATE TABLE dim_location"))
    connection.execute(text("SET FOREIGN_KEY_CHECKS = 1"))


# Load Superstore data
df = pd.read_csv("SuperStoreOrders.csv")

# rename columns to match dimension and fact table schema
df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.head())
print(df.shape)
print(df.columns.tolist())

customers = (
    df[["customer_name", "segment"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

customers["customer_id"] = customers.index + 1
customers = customers[["customer_id", "customer_name", "segment"]]

customers.to_sql(
    "dim_customers",
    engine,
    if_exists="append",
    index=False
)

products = (
    df[["product_id", "product_name", "category", "sub_category"]]
    .drop_duplicates(subset=["product_id"])
)

products.to_sql(
    "dim_products",
    engine,
    if_exists="append",
    index=False
)

ship_modes = df[["ship_mode"]].drop_duplicates()

with engine.begin() as connection:
    for mode in ship_modes["ship_mode"]:
        connection.execute(
            text("INSERT IGNORE INTO dim_ship_mode (ship_mode) VALUES (:mode)"),
            {"mode": mode}
        )

locations = (
    df[["country", "region", "state"]]
    .drop_duplicates()
)

locations.to_sql(
    "dim_location",
    engine,
    if_exists="append",
    index=False
)

customer_map = pd.read_sql("SELECT * FROM dim_customers", engine)
ship_mode_map = pd.read_sql("SELECT * FROM dim_ship_mode", engine)
location_map = pd.read_sql("SELECT * FROM dim_location", engine)

#MERGE IDS
df = df.merge(customer_map, on=["customer_name", "segment"], how="left")
df = df.merge(ship_mode_map, on="ship_mode", how="left")
df = df.merge(location_map, on=["country", "region", "state"], how="left")

#Cleaning numeric columns
# Clean numeric columns
numeric_cols = ["sales", "profit", "discount"]

for col in numeric_cols:
    df[col] = (
        df[col]
        .astype(str)
        .str.replace(",", "", regex=False)
        .astype(float)
    )

df["quantity"] = df["quantity"].astype(int)

#LOADING FACTS TABLE
fact_sales = df[[
    "order_id",
    "order_date",
    "ship_date",
    "customer_id",
    "product_id",
    "ship_mode_id",
    "location_id",
    "sales",
    "quantity",
    "discount",
    "profit"
]].copy()
fact_sales = fact_sales.drop_duplicates(
    subset=["order_id", "product_id"]
)

fact_sales["order_date"] = pd.to_datetime(
    fact_sales["order_date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

fact_sales["ship_date"] = pd.to_datetime(
    fact_sales["ship_date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)
print(fact_sales[["order_date", "ship_date"]].isna().sum())


fact_sales.to_sql(
    "fact_sales",
    engine,
    if_exists="append",
    index=False
)




