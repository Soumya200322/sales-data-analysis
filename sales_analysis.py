import pandas as pd
import matplotlib.pyplot as plt
import os

# Get folder where this script is located
current_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_dir, "sales_data.csv")

df = pd.read_csv(csv_path)

print("First 5 Rows:")
print(df.head())

print("\nShape:")
print(df.shape)

category_sales = df.groupby("Category")["Sales"].sum()

print("\nSales By Category:")
print(category_sales)

category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.savefig("sales_chart.png")

plt.show()