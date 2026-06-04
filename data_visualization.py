import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_excel("cleaned_data.xlsx")

# Product Count Bar Chart
product_counts = df['Product'].value_counts()

plt.figure(figsize=(8,5))
product_counts.plot(kind='bar')
plt.title("Product Counts")
plt.xlabel("Product")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.show()

# Order Status Pie Chart
status_counts = df['OrderStatus'].value_counts()

plt.figure(figsize=(6,6))
status_counts.plot(kind='pie', autopct='%1.1f%%')
plt.title("Order Status Distribution")
plt.ylabel("")
plt.show()

# Total Sales by Product
sales_by_product = df.groupby('Product')['TotalPrice'].sum()

plt.figure(figsize=(8,5))
sales_by_product.plot(kind='bar')
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# Quantity Distribution
plt.figure(figsize=(8,5))
plt.hist(df['Quantity'], bins=5)
plt.title("Quantity Distribution")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

print("Data Visualization Completed Successfully!")