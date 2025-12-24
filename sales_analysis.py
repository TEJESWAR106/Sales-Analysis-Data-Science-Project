import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("sales.csv")

df["Total"] = df["Quantity"] * df["Price"]

overall_total_sales = df["Total"].sum()
print("Overall Total Sales:", overall_total_sales)

product_sales = df.groupby("Product")["Total"].sum()

top_product = product_sales.idxmax()
top_product_sales = product_sales.max()
print("Top-selling Product:", top_product)
print("Top Product Total Sales:", top_product_sales)

plt.figure(figsize=(8, 5))
product_sales.plot(kind="bar", color="skyblue")

plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")

plt.tight_layout()

# 7. Save and show the chart
plt.savefig("sales_bar_chart.png")
print("Bar chart saved as sales_bar_chart.png")

plt.show()
