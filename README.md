# Sales Performance Dashboard

## Overview

This project presents a **Sales Performance Analysis Dashboard** designed to provide clear, actionable insights into sales, profit, quantity, and regional performance. The solution combines **data preparation**, **analysis**, and **interactive visualization** to support data‑driven decision‑making.

The dashboard enables users to quickly assess overall business performance, identify high‑performing categories and regions, track trends over time, and analyze customer‑level contributions.

---

## Objectives

* Analyze overall sales, profit, quantity, and profit margin
* Compare sales performance across product categories
* Evaluate profit contribution by region
* Track sales trends over time
* Enable interactive filtering for deeper analysis

---

## Tools & Technologies

* **Power BI Desktop** – Data modeling and visualization
* **Power Query** – Data cleaning and transformation
* **SQL / CSV Dataset** – Data source (depending on deployment)
* **Python** – Data preprocessing and database connectivity
* **dotenv** – Secure environment variable management (for credentials)

---

## Dataset Description

The dataset contains transactional sales data with the following key fields:

* Order Date / Year
* Region
* Category
* Sub‑Category
* Customer Name
* Sales
* Quantity
* Profit
* Ship Mode

The data is structured to allow aggregation by time, geography, product category, and customer.

---

## Dashboard Features

### KPI Cards

* **Total Sales**
* **Total Quantity**
* **Total Profit**
* **Profit Margin**

These KPIs provide a high‑level snapshot of business performance.

### Visualizations

* **Total Sales by Category** (Bar Chart)
* **Total Profit by Region** (Column Chart)
* **Total Sales by Year** (Line Chart)
* **Customer Sales & Profit Table** (Tabular View)

### Filters & Slicers

* Region
* Ship Mode

These slicers allow users to dynamically filter the entire dashboard and focus on specific segments.

---

## Data Model

* Star‑schema‑style relationships
* Fact table: Sales transactions
* Dimension tables: Date, Region, Category, Customer

This structure ensures efficient querying and responsive visuals.

---

## Setup Instructions

### Power BI

1. Open **Power BI Desktop**
2. Load the dataset (CSV, Excel, or database connection)
3. Transform data using **Power Query** if required
4. Define relationships in **Model View**
5. Build visuals and configure slicers
6. Publish to Power BI Service (optional)

### Environment Variables (Optional – Database Connection)

Create a `.env` file:

```
DB_HOST=localhost
DB_PORT=3306
DB_NAME=sales_db
DB_USER=username
DB_PASSWORD=password
```

Load variables securely in Python using `python-dotenv`.

---

## Key Insights Enabled

* Identification of top‑performing product categories
* Regional profit contribution analysis
* Year‑over‑year sales growth tracking
* Customer‑level profitability insights

---

## Best Practices Applied

* Clear KPI hierarchy
* Consistent color usage
* Minimal visual clutter
* Interactive filtering
* Secure credential handling

---

## Future Enhancements

* Forecasting using time‑series models
* Drill‑through pages for region or customer details
* Role‑level security (RLS)
* Integration with live databases
* Automated refresh scheduling

---

## Author

**Daisy Achieng**
Data Analytics & Software Engineering

---

## License

This project is intended for **academic, learning, and portfolio purposes**.

---

## Screenshots
![Dashboard Screenshot](images/sales%20perfomance.PNG)
![Dashboard Screenshot](images/region%20mode.PNG)

