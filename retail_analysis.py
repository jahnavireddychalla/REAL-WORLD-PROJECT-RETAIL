import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("sales_data.csv", encoding="latin1")
print(df.head())

print("\nDataset Info")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

print("\nStatistics")
print(df.describe())

# Sales Distribution
plt.figure(figsize=(8,5))
sns.histplot(df['Sales'], bins=30)
plt.title("Sales Distribution")
plt.savefig("charts/sales_distribution.png")
plt.close()

# Profit Distribution
plt.figure(figsize=(8,5))
sns.histplot(df['Profit'], bins=30)
plt.title("Profit Distribution")
plt.savefig("charts/profit_distribution.png")
plt.close()

# Category Sales
plt.figure(figsize=(8,5))
sns.barplot(x='Category', y='Sales', data=df)
plt.title("Category vs Sales")
plt.savefig("charts/category_sales.png")
plt.close()

print("\nPROJECT COMPLETED SUCCESSFULLY")