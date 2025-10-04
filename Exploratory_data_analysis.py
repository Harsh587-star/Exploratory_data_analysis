# ===========================
# Retail Sales Analysis
# IDLE Compatible Version
# ===========================

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# ===========================
# Step 1: Load datasets
# ===========================
retail_file = r"C:\Users\hr479\Downloads\archive (1)\retail_sales_dataset.csv"
menu_file = r"C:\Users\hr479\Downloads\archive (2)\menu.csv"

retail = pd.read_csv(retail_file)
menu = pd.read_csv(menu_file)

# ===========================
# Step 2: Data Cleaning
# ===========================
retail['Date'] = pd.to_datetime(retail['Date'], errors='coerce')
retail['Total Amount'] = pd.to_numeric(retail['Total Amount'], errors='coerce')
retail = retail.dropna(subset=['Date','Total Amount'])

print("✅ Dataset Info:")
print(retail.info())
print("\n✅ First 5 rows:")
print(retail.head())

# ===========================
# Step 3: Descriptive Statistics
# ===========================
print("\n=== Descriptive Statistics ===")
print(retail.describe(include='all'))

# ===========================
# Step 4: Monthly Sales Trend
# ===========================
monthly_sales = retail.groupby(pd.Grouper(key='Date', freq='M'))['Total Amount'].sum()

plt.figure(figsize=(10,5))
monthly_sales.plot(marker='o')
plt.title("Monthly Sales Trend")
plt.ylabel("Total Sales")
plt.xlabel("Month")
plt.show()

# ===========================
# Step 5: Top Product Categories
# ===========================
top_products = retail.groupby('Product Category')['Total Amount'].sum().sort_values(ascending=False)

plt.figure(figsize=(10,5))
sns.barplot(x=top_products.index, y=top_products.values)
plt.title("Top Product Categories by Sales")
plt.xticks(rotation=45)
plt.show()

# ===========================
# Step 6: Customer Analysis (RFM)
# ===========================
rfm = retail.groupby('Customer ID').agg({
    'Date': lambda x: (retail['Date'].max() - x.max()).days,
    'Transaction ID': 'count',
    'Total Amount': 'sum'
})

rfm.rename(columns={'Date':'Recency','Transaction ID':'Frequency','Total Amount':'Monetary'}, inplace=True)
print("\nRFM Table (First 5 Customers):")
print(rfm.head())

# ===========================
# Step 7: Correlation Heatmap
# ===========================
plt.figure(figsize=(8,6))
sns.heatmap(retail.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
