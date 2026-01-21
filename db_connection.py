from sqlalchemy import create_engine, text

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

with engine.connect() as connection:
    

    connection.execute(text("CREATE DATABASE IF NOT EXISTS sales_Perfomance"))
    connection.execute(text("USE Sales_Perfomance"))

    # Customer Table
    connection.execute(text("""
    CREATE TABLE dim_customers (
        customer_id VARCHAR(20) PRIMARY KEY,
        customer_name VARCHAR(100),
        segment VARCHAR(50)
    );
    """))

    #Products Table
    connection .execute(text("""
    CREATE TABLE dim_products (
        product_id VARCHAR(20) PRIMARY KEY,
        product_name VARCHAR(100),
        category VARCHAR(50),
        sub_category VARCHAR(50)
    );
    """))

    #Ship mode Table
    connection.execute(text("""
    CREATE TABLE dim_ship_mode (
        ship_mode_id INT AUTO_INCREMENT PRIMARY KEY,
        ship_mode VARCHAR(50)
    );
    """))

    #Location Table
    connection.execute(text("""
    CREATE TABLE dim_location (
        location_id INT AUTO_INCREMENT PRIMARY KEY,
        country VARCHAR(50),
        region VARCHAR(50),
        state VARCHAR(50),
        city VARCHAR(50)
    );
    """))

    #Sales Table
    connection.execute(text("""
    CREATE TABLE fact_sales (
        order_id VARCHAR(20),
        order_date DATE,
        ship_date DATE,

        customer_id VARCHAR(20),
        product_id VARCHAR(20),
        ship_mode_id INT,
        location_id INT,

        sales DECIMAL(10,2),
        quantity INT,
        discount DECIMAL(4,2),
        profit DECIMAL(10,2),

        PRIMARY KEY (order_id, product_id),

        FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id),
        FOREIGN KEY (product_id) REFERENCES dim_products(product_id),
        FOREIGN KEY (ship_mode_id) REFERENCES dim_ship_mode(ship_mode_id),
        FOREIGN KEY (location_id) REFERENCES dim_location(location_id)
    );
    """))



connection = engine.connect()
print("Connected to the database successfully.")

