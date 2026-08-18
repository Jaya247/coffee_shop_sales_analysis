# 🟡 Power BI Dashboard Guide & DAX Reference

A step-by-step guide to building the **Coffee Shop Sales Analysis Dashboard** in Power BI Desktop.

---

## 📌 Step 1: Connect Power BI to Data Source

1. Open **Power BI Desktop**.
2. Click on **Get Data** -> **Excel Workbook** (or **Text/CSV**).
3. Select `coffee_shop_sales.csv` or `coffee_shop_sales.xlsx` from your project folder.
4. Click **Load** (Data is already clean, no transformation required in Power Query).

---

## 📌 Step 2: Create DAX Measures

Go to the **Modeling** tab -> **New Measure** and paste the following simple DAX formulas:

### 1. Total Revenue (INR ₹)
```dax
Total Revenue = SUM(coffee_shop_sales[Total_Price_INR])
```

### 2. Total Orders Count
```dax
Total Orders = DISTINCTCOUNT(coffee_shop_sales[Order_ID])
```

### 3. Total Items Sold
```dax
Total Items Sold = SUM(coffee_shop_sales[Quantity])
```

### 4. Average Order Value (AOV)
```dax
Avg Order Value = DIVIDE([Total Revenue], [Total Orders], 0)
```

---

## 📌 Step 3: Dashboard Layout & Visual Setup

Create a single-page canvas in Power BI with the following recommended layout:

### 1. Top Header Row (KPI Cards)
- **Card 1**: `Total Revenue` (Format as Currency ₹)
- **Card 2**: `Total Orders` (Format as Whole Number)
- **Card 3**: `Total Items Sold` (Format as Whole Number)
- **Card 4**: `Avg Order Value` (Format as Currency ₹)

### 2. Main Visual Charts Row
- **Clustered Bar Chart**:
  - *Y-Axis*: `Category`
  - *X-Axis*: `Total Revenue`
  - *Title*: Sales Revenue by Product Category

- **Donut Chart**:
  - *Legend*: `Payment_Method`
  - *Values*: `Total Revenue`
  - *Title*: Revenue Share by Payment Method

- **Clustered Column Chart**:
  - *X-Axis*: `Store_Location`
  - *Y-Axis*: `Total Revenue`
  - *Title*: Revenue by Store Location

### 3. Interactive Slicers (Filters)
- **Slicer 1 (Date Range)**: Field `Order_Date` (Relative date slider).
- **Slicer 2 (Category Filter)**: Field `Category` (Dropdown).

---

## 📌 Step 4: Formatting & Styling

- **Theme**: Use *Executive* or *City park* palette (Warm coffee tones: Brown `#4A2E2B`, Gold `#D4AF37`).
- Enable **Data Labels** on Bar & Column charts.
- Turn on **Card Shadows** and **Border Radiuses (8px)** for a clean modern aesthetic.
