import os
import random
import sqlite3
import pandas as pd
import numpy as np

def build_coffee_shop_project():
    """
    Step 1: Generate simple Excel & CSV Dataset for Coffee Shop Sales Analysis
    """
    random.seed(101)
    np.random.seed(101)
    
    target_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Products & Price List (INR ₹)
    products_dict = {
        "Hot Coffee": [
            ("Espresso", 120),
            ("Cappuccino", 180),
            ("Caffe Latte", 200),
            ("Americano", 150)
        ],
        "Cold Coffee": [
            ("Iced Cold Coffee", 220),
            ("Frappe", 250),
            ("Iced Latte", 230),
            ("Chocolate Cold Coffee", 260)
        ],
        "Tea & Beverages": [
            ("Masala Chai", 80),
            ("Green Tea", 100),
            ("Iced Peach Tea", 160),
            ("Hot Chocolate", 210)
        ],
        "Bakery & Snacks": [
            ("Butter Croissant", 140),
            ("Chocolate Muffin", 130),
            ("Paneer Tikka Sandwich", 190),
            ("Garlic Bread", 160)
        ]
    }
    
    payment_methods = ["UPI (GPay/PhonePe)", "Cash", "Credit Card", "Debit Card"]
    locations = ["Connaught Place (Delhi)", "Bandra (Mumbai)", "Koramangala (Bengaluru)", "Cyber City (Gurugram)"]
    
    n_records = 500
    data = []
    
    start_date = pd.to_datetime("2025-01-01")
    
    for i in range(1, n_records + 1):
        order_id = 1000 + i
        
        days_offset = random.randint(0, 90)
        order_date = start_date + pd.Timedelta(days=days_offset)
        
        # Peak hours: Morning (8-11 AM), Afternoon (1-4 PM), Evening (5-9 PM)
        hour = random.choice([8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20])
        minute = random.randint(0, 59)
        order_time = f"{hour:02d}:{minute:02d}:00"
        
        category = random.choice(list(products_dict.keys()))
        prod_tuple = random.choice(products_dict[category])
        product_name, unit_price = prod_tuple[0], prod_tuple[1]
        
        quantity = random.choices([1, 2, 3, 4], weights=[0.6, 0.25, 0.1, 0.05])[0]
        total_price = quantity * unit_price
        
        payment = random.choices(payment_methods, weights=[0.55, 0.20, 0.15, 0.10])[0]
        location = random.choice(locations)
        
        data.append({
            "Order_ID": order_id,
            "Order_Date": order_date.strftime("%Y-%m-%d"),
            "Order_Time": order_time,
            "Category": category,
            "Product_Name": product_name,
            "Quantity": quantity,
            "Unit_Price_INR": unit_price,
            "Total_Price_INR": total_price,
            "Payment_Method": payment,
            "Store_Location": location
        })
        
    df = pd.DataFrame(data)
    
    # Export CSV & Excel files
    csv_path = os.path.join(target_dir, "coffee_shop_sales.csv")
    excel_path = os.path.join(target_dir, "coffee_shop_sales.xlsx")
    
    df.to_csv(csv_path, index=False)
    
    try:
        df.to_excel(excel_path, index=False, engine="openpyxl")
        print(f"[SUCCESS] Exported Excel file: {excel_path}")
    except Exception as e:
        print(f"[NOTE] Exported CSV file: {csv_path}")

    # Step 2: Create SQLite DB and run SQL queries to verify SQL analysis
    db_path = os.path.join(target_dir, "coffee_shop.db")
    conn = sqlite3.connect(db_path)
    df.to_sql("sales", conn, if_exists="replace", index=False)
    
    print("\n--- SQL ANALYSIS SAMPLE OUTPUTS ---")
    
    # Query 1: Overall KPIs
    kpi_query = """
    SELECT 
        SUM(Total_Price_INR) AS Total_Revenue_INR,
        COUNT(DISTINCT Order_ID) AS Total_Orders,
        SUM(Quantity) AS Total_Items_Sold,
        ROUND(AVG(Total_Price_INR), 2) AS Avg_Order_Value_INR
    FROM sales;
    """
    kpi_df = pd.read_sql_query(kpi_query, conn)
    print("\n1. Overall Sales KPIs:")
    print(kpi_df.to_string(index=False))
    
    # Query 2: Sales by Category
    cat_query = """
    SELECT 
        Category,
        COUNT(Order_ID) AS Total_Orders,
        SUM(Total_Price_INR) AS Total_Sales_INR,
        ROUND(SUM(Total_Price_INR) * 100.0 / (SELECT SUM(Total_Price_INR) FROM sales), 2) AS Revenue_Share_Pct
    FROM sales
    GROUP BY Category
    ORDER BY Total_Sales_INR DESC;
    """
    cat_df = pd.read_sql_query(cat_query, conn)
    print("\n2. Sales Breakdown by Category:")
    print(cat_df.to_string(index=False))
    
    # Query 3: Top 5 Selling Products
    top_prod_query = """
    SELECT 
        Product_Name,
        Category,
        SUM(Quantity) AS Total_Quantity_Sold,
        SUM(Total_Price_INR) AS Total_Revenue_INR
    FROM sales
    GROUP BY Product_Name, Category
    ORDER BY Total_Revenue_INR DESC
    LIMIT 5;
    """
    top_prod_df = pd.read_sql_query(top_prod_query, conn)
    print("\n3. Top 5 Best-Selling Products:")
    print(top_prod_df.to_string(index=False))
    
    conn.close()
    print("\n[SUCCESS] Project data generation and SQL verification complete!")

if __name__ == "__main__":
    build_coffee_shop_project()
