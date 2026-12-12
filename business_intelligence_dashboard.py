
"""
PROJECT: BUSINESS INTELLIGENCE DASHBOARD
MODULE 04 - CODOMAX DATA SCIENCE INTERNSHIP

This single Python program:
1. Creates a sample business sales dataset.
2. Cleans and validates the data.
3. Performs sales, customer, product and regional analysis.
4. Calculates business KPIs.
5. Generates charts and business insights.
6. Exports CSV and text reports.

Required libraries:
pandas
matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

OUTPUT = Path("business_dashboard_outputs")
OUTPUT.mkdir(exist_ok=True)

# =====================================================
# 1. CREATE BUSINESS SALES DATASET
# =====================================================

data = [
["ORD001","2026-01-05","C001","Aarav","Consumer","West","Mumbai","Laptop","Electronics",1,55000,0],
["ORD002","2026-01-10","C006","Ishita","Consumer","South","Chennai","Keyboard","Electronics",2,1800,5],
["ORD003","2026-01-15","C011","Reyansh","Small Business","West","Nashik","Calculator","Stationery",3,900,10],
["ORD004","2026-01-20","C005","Kabir","Corporate","East","Kolkata","Printer","Electronics",4,16000,0],
["ORD005","2026-01-25","C010","Siya","Consumer","North","Chandigarh","Pen Set","Stationery",5,180,15],
["ORD006","2026-01-30","C003","Rohan","Consumer","West","Mumbai","Headphones","Electronics",2,2500,5],
["ORD007","2026-02-04","C009","Vivaan","Corporate","South","Chennai","Notebook Pack","Stationery",1,250,0],
["ORD008","2026-02-09","C002","Anaya","Corporate","West","Nashik","Monitor","Electronics",6,14000,10],
["ORD009","2026-02-14","C007","Arjun","Small Business","East","Patna","Bookshelf","Furniture",1,7500,0],
["ORD010","2026-02-19","C001","Aarav","Consumer","North","Chandigarh","Smartphone","Electronics",2,22000,5],
["ORD011","2026-02-24","C006","Ishita","Consumer","West","Mumbai","Desk","Furniture",3,9000,10],
["ORD012","2026-03-01","C011","Reyansh","Small Business","South","Chennai","Laptop","Electronics",4,55000,0],
["ORD013","2026-03-06","C005","Kabir","Corporate","North","Delhi","Office Chair","Furniture",5,6500,15],
["ORD014","2026-03-11","C010","Siya","Consumer","East","Patna","Calculator","Stationery",2,900,5],
["ORD015","2026-03-16","C003","Rohan","Consumer","North","Chandigarh","Keyboard","Electronics",1,1800,0],
["ORD016","2026-03-21","C009","Vivaan","Corporate","West","Mumbai","Pen Set","Stationery",6,180,10],
["ORD017","2026-03-26","C002","Anaya","Corporate","South","Hyderabad","Printer","Electronics",1,16000,0],
["ORD018","2026-03-31","C007","Arjun","Small Business","North","Delhi","Notebook Pack","Stationery",2,250,5],
["ORD019","2026-04-05","C001","Aarav","Consumer","East","Patna","Headphones","Electronics",3,2500,10],
["ORD020","2026-04-10","C006","Ishita","Consumer","North","Chandigarh","Bookshelf","Furniture",4,7500,0],
["ORD021","2026-04-15","C011","Reyansh","Small Business","West","Pune","Monitor","Electronics",5,14000,15],
["ORD022","2026-04-20","C005","Kabir","Corporate","South","Hyderabad","Desk","Furniture",2,9000,5],
["ORD023","2026-04-25","C010","Siya","Consumer","North","Delhi","Smartphone","Electronics",1,22000,0],
["ORD024","2026-04-30","C003","Rohan","Consumer","East","Patna","Office Chair","Furniture",6,6500,10],
["ORD025","2026-05-05","C009","Vivaan","Corporate","South","Bengaluru","Laptop","Electronics",1,55000,0],
["ORD026","2026-05-10","C002","Anaya","Corporate","West","Pune","Keyboard","Electronics",2,1800,5],
["ORD027","2026-05-15","C007","Arjun","Small Business","South","Hyderabad","Calculator","Stationery",3,900,10],
["ORD028","2026-05-20","C001","Aarav","Consumer","North","Delhi","Printer","Electronics",4,16000,0],
["ORD029","2026-05-25","C006","Ishita","Consumer","East","Bhubaneswar","Pen Set","Stationery",5,180,15],
["ORD030","2026-05-30","C011","Reyansh","Small Business","South","Bengaluru","Headphones","Electronics",2,2500,5],
["ORD031","2026-06-04","C005","Kabir","Corporate","West","Pune","Notebook Pack","Stationery",1,250,0],
["ORD032","2026-06-09","C010","Siya","Consumer","South","Hyderabad","Monitor","Electronics",6,14000,10],
["ORD033","2026-06-14","C003","Rohan","Consumer","North","Jaipur","Bookshelf","Furniture",1,7500,0],
["ORD034","2026-06-19","C009","Vivaan","Corporate","East","Bhubaneswar","Smartphone","Electronics",2,22000,5],
["ORD035","2026-06-24","C002","Anaya","Corporate","South","Bengaluru","Desk","Furniture",3,9000,10],
["ORD036","2026-06-29","C007","Arjun","Small Business","West","Pune","Laptop","Electronics",4,55000,0],
["ORD037","2026-07-04","C001","Aarav","Consumer","East","Kolkata","Office Chair","Furniture",5,6500,15],
["ORD038","2026-07-09","C006","Ishita","Consumer","North","Jaipur","Calculator","Stationery",2,900,5],
["ORD039","2026-07-14","C011","Reyansh","Small Business","East","Bhubaneswar","Keyboard","Electronics",1,1800,0],
["ORD040","2026-07-19","C005","Kabir","Corporate","South","Bengaluru","Pen Set","Stationery",6,180,10],
["ORD041","2026-07-24","C010","Siya","Consumer","West","Nashik","Printer","Electronics",1,16000,0],
["ORD042","2026-07-29","C003","Rohan","Consumer","East","Kolkata","Notebook Pack","Stationery",2,250,5],
["ORD043","2026-08-03","C009","Vivaan","Corporate","North","Jaipur","Headphones","Electronics",3,2500,10],
["ORD044","2026-08-08","C002","Anaya","Corporate","East","Bhubaneswar","Bookshelf","Furniture",4,7500,0],
["ORD045","2026-08-13","C007","Arjun","Small Business","South","Chennai","Monitor","Electronics",5,14000,15],
["ORD046","2026-08-18","C001","Aarav","Consumer","West","Nashik","Desk","Furniture",2,9000,5],
["ORD047","2026-08-23","C006","Ishita","Consumer","East","Kolkata","Smartphone","Electronics",1,22000,0],
["ORD048","2026-08-28","C011","Reyansh","Small Business","North","Jaipur","Office Chair","Furniture",6,6500,10]
]

columns = [
    "Order_ID", "Order_Date", "Customer_ID", "Customer_Name",
    "Customer_Segment", "Region", "City", "Product", "Category",
    "Quantity", "Unit_Price_INR", "Discount_Percent"
]

df = pd.DataFrame(data, columns=columns)

# =====================================================
# 2. DATA CLEANING AND VALIDATION
# =====================================================

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

numeric_columns = [
    "Quantity", "Unit_Price_INR", "Discount_Percent"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

df.drop_duplicates(subset="Order_ID", inplace=True)
df.dropna(inplace=True)

df = df[
    (df["Quantity"] > 0) &
    (df["Unit_Price_INR"] >= 0) &
    (df["Discount_Percent"].between(0, 100))
].copy()

df["Net_Sales_INR"] = (
    df["Quantity"] * df["Unit_Price_INR"] *
    (1 - df["Discount_Percent"] / 100)
)

df["Month"] = df["Order_Date"].dt.strftime("%Y-%m")

df.to_csv(OUTPUT / "business_sales_data.csv", index=False)

print("\nDATA VALIDATION")
print("Records:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate orders:", df["Order_ID"].duplicated().sum())

# =====================================================
# 3. SALES PERFORMANCE ANALYSIS
# =====================================================

total_sales = df["Net_Sales_INR"].sum()
total_orders = df["Order_ID"].nunique()
total_customers = df["Customer_ID"].nunique()
total_units = df["Quantity"].sum()
average_order_value = total_sales / total_orders

print("\nSALES PERFORMANCE")
print(f"Total Sales: Rs. {total_sales:,.2f}")
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Units Sold:", total_units)
print(f"Average Order Value: Rs. {average_order_value:,.2f}")

# =====================================================
# 4. REGIONAL ANALYSIS
# =====================================================

regional_sales = df.groupby("Region")["Net_Sales_INR"].sum().sort_values(
    ascending=False
)

print("\nREGIONAL SALES ANALYSIS")
print(regional_sales)

# =====================================================
# 5. PRODUCT AND CATEGORY ANALYSIS
# =====================================================

category_sales = df.groupby("Category")["Net_Sales_INR"].sum().sort_values(
    ascending=False
)

product_sales = df.groupby("Product")["Net_Sales_INR"].sum().sort_values(
    ascending=False
)

print("\nCATEGORY SALES")
print(category_sales)

print("\nTOP 5 PRODUCTS")
print(product_sales.head(5))

# =====================================================
# 6. CUSTOMER ANALYSIS
# =====================================================

customer_sales = df.groupby(
    ["Customer_ID", "Customer_Name"]
)["Net_Sales_INR"].sum().sort_values(ascending=False)

segment_sales = df.groupby(
    "Customer_Segment"
)["Net_Sales_INR"].sum().sort_values(ascending=False)

print("\nTOP CUSTOMERS")
print(customer_sales.head(5))

print("\nCUSTOMER SEGMENT ANALYSIS")
print(segment_sales)

# =====================================================
# 7. MONTHLY SALES TREND
# =====================================================

monthly_sales = df.groupby("Month")["Net_Sales_INR"].sum().sort_index()

print("\nMONTHLY SALES")
print(monthly_sales)

# =====================================================
# 8. BUSINESS INSIGHTS
# =====================================================

insights = [
    f"The leading sales region is {regional_sales.idxmax()}.",
    f"The highest sales category is {category_sales.idxmax()}.",
    f"The top product by sales revenue is {product_sales.idxmax()}.",
    f"The highest-value customer is {customer_sales.idxmax()[1]}.",
    f"The strongest sales month is {monthly_sales.idxmax()}.",
    f"The leading customer segment is {segment_sales.idxmax()}."
]

print("\nKEY BUSINESS INSIGHTS")

for i, insight in enumerate(insights, start=1):
    print(f"{i}. {insight}")

# =====================================================
# 9. GENERATE VISUALIZATIONS
# =====================================================

def create_chart(series, title, xlabel, ylabel, filename):
    plt.figure(figsize=(10, 5))
    series.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT / filename, dpi=150)
    plt.close()

create_chart(
    regional_sales, "Sales by Region", "Region",
    "Sales (INR)", "sales_by_region.png"
)

create_chart(
    category_sales, "Sales by Category", "Category",
    "Sales (INR)", "sales_by_category.png"
)

create_chart(
    product_sales.head(5), "Top 5 Products",
    "Product", "Sales (INR)", "top_products.png"
)

create_chart(
    monthly_sales, "Monthly Sales Trend",
    "Month", "Sales (INR)", "monthly_sales.png"
)

create_chart(
    segment_sales, "Sales by Customer Segment",
    "Segment", "Sales (INR)", "customer_segments.png"
)

# =====================================================
# 10. EXPORT BUSINESS ANALYSIS REPORT
# =====================================================

with open(
    OUTPUT / "business_analysis_report.txt",
    "w",
    encoding="utf-8"
) as report:

    report.write("BUSINESS INTELLIGENCE ANALYSIS REPORT\n")
    report.write("=" * 45 + "\n\n")

    report.write(f"Total Sales: Rs. {total_sales:,.2f}\n")
    report.write(f"Total Orders: {total_orders}\n")
    report.write(f"Unique Customers: {total_customers}\n")
    report.write(f"Units Sold: {total_units}\n")
    report.write(
        f"Average Order Value: Rs. {average_order_value:,.2f}\n\n"
    )

    report.write("REGIONAL SALES\n")
    report.write(regional_sales.to_string())
    report.write("\n\nCATEGORY SALES\n")
    report.write(category_sales.to_string())
    report.write("\n\nMONTHLY SALES\n")
    report.write(monthly_sales.to_string())
    report.write("\n\nBUSINESS INSIGHTS\n")

    for i, insight in enumerate(insights, start=1):
        report.write(f"{i}. {insight}\n")

# =====================================================
# 11. FINAL EXECUTION SUMMARY
# =====================================================

print("\n" + "=" * 50)
print("BUSINESS INTELLIGENCE ANALYSIS COMPLETED")
print("=" * 50)

print("Dataset and reports saved in:", OUTPUT.resolve())
print("Generated charts: 5")
print("Generated report: business_analysis_report.txt")
print("Generated dataset: business_sales_data.csv")
print("\nNext: Import the generated CSV into Tableau Public.")
