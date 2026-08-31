# Customer Shopping Behavior Analysis
# Python: Pandas + NumPy + Matplotlib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

script_dir = Path(__file__).resolve().parent
data_locations = [
    script_dir / "data",
    script_dir.parent / "data",
    script_dir,
]
data_dir = next(
    location
    for location in data_locations
    if (location / "customer_shopping_behavior.csv").exists()
)

raw_data_path = data_dir / "customer_shopping_behavior.csv"
cleaned_data_path = data_dir / "cleaned_customer_shopping_behavior.csv"
df = pd.read_csv(raw_data_path)
print(df.shape)
print(df.head())

# Data quality
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

# Fill missing ratings with category median
df["review_rating"] = df.groupby("category")["review_rating"].transform(
    lambda s: s.fillna(s.median())
)

# Feature engineering
def age_group(age):
    if age < 25: return "Young Adult"
    if age < 40: return "Adult"
    if age < 55: return "Middle Aged"
    return "Senior"

df["age_group"] = df["age"].apply(age_group)
freq_days = {"Weekly":7, "Fortnightly":14, "Monthly":30, "Quarterly":90, "Annually":365}
df["purchase_frequency_days"] = df["frequency_of_purchases"].map(freq_days)

# KPIs
print("Total Revenue:", round(df["purchase_amount"].sum(),2))
print("Average Purchase:", round(df["purchase_amount"].mean(),2))
print("Average Rating:", round(df["review_rating"].mean(),2))

print("\nRevenue by category:")
print(df.groupby("category")["purchase_amount"].sum().sort_values(ascending=False))

print("\nRevenue by subscription:")
print(df.groupby("subscription_status")["purchase_amount"].agg(["count","sum","mean"]))

print("\nTop products:")
print(df.groupby("item_purchased")["purchase_amount"].agg(["count","sum","mean"])
        .sort_values("sum",ascending=False).head(10))

# Simple visualization
category_sales = df.groupby("category")["purchase_amount"].sum().sort_values(ascending=False)
category_sales.plot(kind="bar", title="Revenue by Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# Export cleaned data for SQL/Power BI
df.to_csv(cleaned_data_path, index=False)
print("Cleaned dataset exported.")
