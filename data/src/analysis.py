
import pandas as pd

# Load sales dataset
df = pd.read_csv("data/sales_data.csv")

# Calculate revenue for each order
df["revenue"] = df["quantity"] * df["unit_price"]

# Total revenue
total_revenue = df["revenue"].sum()

# Total orders
total_orders = df["order_id"].nunique()

# Best-selling products
product_sales = df.groupby("product")["quantity"].sum()
best_selling_product = product_sales.idxmax()

# Revenue by region
regional_sales = df.groupby("region")["revenue"].sum()

# Display results
print("SALES DATA ANALYSIS")
print("-------------------")

print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Best-Selling Product:", best_selling_product)

print("\nRevenue by Region:")
print(regional_sales)
