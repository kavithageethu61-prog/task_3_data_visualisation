# TASK 3: DATA VISUALIZATION

# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os 

# Step 2: Load dataset
df = pd.read_csv("data.csv")

# Step 3: Display dataset
print("SALES DATASET")
print(df.head())

print("\nDataset Information:")
print(df.info())

# Step 4: Calculate important information
print("\nTotal Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())

# Set visualization style
sns.set_theme(style="whitegrid")

# Create output folder
os.makedirs("outputs", exist_ok=True)

# GRAPH 1: Product-wise Sales
plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="Product",
    y="Sales",
    estimator=sum,
    errorbar=None
)

plt.title("Product-wise Total Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("outputs/product_sales.png")
plt.show()

# GRAPH 2: Category-wise Sales
plt.figure(figsize=(7, 5))

category_sales = df.groupby("Category")["Sales"].sum()

plt.pie(
    category_sales,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Sales Distribution")
plt.tight_layout()
plt.savefig("outputs/category_sales.png")
plt.show()

# GRAPH 3: Region-wise Sales
plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="Region",
    y="Sales",
    estimator=sum,
    errorbar=None
)

plt.title("Region-wise Sales Performance")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("outputs/region_sales.png")
plt.show()

# GRAPH 4: Sales vs Profit
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    hue="Category",
    s=100
)

plt.title("Sales vs Profit Analysis")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("outputs/sales_profit.png")
plt.show()

# GRAPH 5: Correlation Heatmap
plt.figure(figsize=(7, 5))

numeric_data = df[
    ["Sales", "Profit", "Quantity"]
]

sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Sales Dataset Correlation Heatmap")
plt.tight_layout()
plt.savefig("outputs/correlation_heatmap.png")
plt.show()

# Step 5: Final output
print("\nVisualization completed successfully!")
print("All charts saved inside the outputs folder.")
