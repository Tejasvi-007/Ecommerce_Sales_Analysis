import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/sales_data.csv")

# Product Sales
product_sales = df.groupby("Product")["Total_Sales"].sum()

# Bar Chart
product_sales.plot(kind="bar", figsize=(8,5))
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/product_sales.png")
plt.show()

# Region Sales
region_sales = df.groupby("Region")["Total_Sales"].sum()

# Pie Chart
region_sales.plot(kind="pie", autopct="%1.1f%%", figsize=(6,6))
plt.title("Sales by Region")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/region_sales.png")
plt.show()

print("Charts Saved Successfully")