import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
data = pd.read_csv("monthly_sales.csv")

# Display first few rows
print("Dataset Preview:")
print(data.head())

# Dataset info
print("\nDataset Information:")
print(data.info())

# Statistical summary
print("\nStatistical Summary:")
print(data.describe())

# Calculate averages
avg_A = data["Product_A"].mean()
avg_B = data["Product_B"].mean()
avg_C = data["Product_C"].mean()

print("\nAverage Sales:")
print("Product A:", avg_A)
print("Product B:", avg_B)
print("Product C:", avg_C)

# Bar Chart
plt.figure()
plt.bar(["Product A", "Product B", "Product C"], [avg_A, avg_B, avg_C])
plt.title("Average Product Sales")
plt.xlabel("Products")
plt.ylabel("Average Sales")
plt.show()

# Scatter Plot
plt.figure()
plt.scatter(data["Product_A"], data["Total_Sales"])
plt.title("Product A vs Total Sales")
plt.xlabel("Product A Sales")
plt.ylabel("Total Sales")
plt.show()

# Heatmap
plt.figure()
correlation = data.corr()
sns.heatmap(correlation, annot=True)
plt.title("Sales Correlation Heatmap")
plt.show()
