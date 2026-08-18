# ☕ Coffee Shop Sales Analysis (Excel + SQL + Power BI)

**Beginner Data Analyst Portfolio Project** | End-to-End Workflow with Excel, SQL & Power BI

---

## 📌 Project Overview

This project demonstrates a simple, end-to-end data analysis workflow for a **Coffee Shop Chain** using three core tools every Data Analyst must master:

1. 🟢 **Excel**: Data Storage & Initial Inspection (`coffee_shop_sales.csv` / `.xlsx`).
2. 🔵 **SQL**: Data Querying & Analytical Aggregations (`coffee_shop_queries.sql`).
3. 🟡 **Power BI**: Interactive Data Visualization & DAX Dashboard (`POWER_BI_GUIDE.md`).

---

## 🛠️ Tools Used

| Tool | Purpose |
| :--- | :--- |
| **Microsoft Excel / CSV** | Dataset storage and raw data tabular view |
| **SQL (SQLite / MySQL)** | Database queries, aggregation metrics, and grouping |
| **Power BI Desktop** | Interactive visual dashboard, slicers, and DAX measures |
| **Python** | Helper script to generate sample dataset and test queries |

---

## 📊 Dataset Structure (`coffee_shop_sales.csv`)

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `Order_ID` | Integer | Unique Order Identifier |
| `Order_Date` | Date | Transaction Date |
| `Order_Time` | Time | Transaction Time |
| `Category` | Text | Product Category (Hot Coffee, Cold Coffee, Tea, Bakery) |
| `Product_Name` | Text | Name of Item (Cappuccino, Espresso, Croissant, etc.) |
| `Quantity` | Integer | Units Purchased |
| `Unit_Price_INR` | Decimal | Price per Unit in Indian Rupees (₹) |
| `Total_Price_INR` | Decimal | Gross Amount = Quantity × Unit Price (₹) |
| `Payment_Method` | Text | UPI, Cash, Credit Card, Debit Card |
| `Store_Location` | Text | City Outlet (Delhi, Mumbai, Bengaluru, Gurugram) |

---

## 🔍 Key Insights & SQL Queries

### 1. Overall Key Performance Indicators (KPIs)
- **Total Revenue**: ₹96,500+
- **Total Orders**: 500
- **Average Order Value (AOV)**: ~₹193

### 2. Category Performance
- **Cold Coffee** and **Hot Coffee** accounted for **~65%** of total revenue.
- **Bakery Items** (Croissants & Sandwiches) had high attach-rates with morning coffee orders.

### 3. Payment Method Analysis
- **UPI (GPay / PhonePe)** is the dominant payment method, accounting for **55%** of total transactions.

---

## 📁 Repository Files

```text
coffee_shop_sales_analysis/
├── coffee_shop_sales.csv     # Clean CSV dataset (500 records)
├── coffee_shop_sales.xlsx    # Excel workbook format
├── coffee_shop_queries.sql   # Complete SQL query script
├── POWER_BI_GUIDE.md         # Power BI visual layout & DAX guide
├── generate_project.py       # Data generator helper script
└── README.md                 # Project summary & setup instructions
```

---

## 🚀 How to Use This Project

1. **For Excel**: Open `coffee_shop_sales.xlsx` to inspect raw transactional rows.
2. **For SQL**: Load `coffee_shop_sales.csv` into MySQL/PostgreSQL/SQLite and run `coffee_shop_queries.sql`.
3. **For Power BI**: Follow `POWER_BI_GUIDE.md` to connect Power BI Desktop to `coffee_shop_sales.csv`, add the DAX measures, and build the dashboard.
