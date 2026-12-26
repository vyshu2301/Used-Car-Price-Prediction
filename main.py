
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

os.makedirs("reports", exist_ok=True)
os.makedirs("models", exist_ok=True)

# 1. Load Dataset
df = pd.read_csv("dataset/car data.csv")

print("USED CAR PRICE PREDICTION")
print("=" * 40)

# 2. Data Cleaning
print("\nMissing Values:")
print(df.isnull().sum())

df = df.drop_duplicates()

df.to_csv("dataset/cleaned_car_data.csv", index=False)

print("\nCleaned Dataset Shape:", df.shape)

# 3. Data Analysis
print("\nFuel Type Count:")
print(df["Fuel_Type"].value_counts())

print("\nTransmission Count:")
print(df["Transmission"].value_counts())

print("\nSeller Type Count:")
print(df["Seller_Type"].value_counts())

# 4. Fuel Type Chart
plt.figure(figsize=(8, 5))
df["Fuel_Type"].value_counts().plot(kind="bar")
plt.title("Fuel Type Distribution")
plt.xlabel("Fuel Type")
plt.ylabel("Number of Cars")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("reports/fuel_type_distribution.png")
plt.show()

# 5. Transmission Chart
plt.figure(figsize=(8, 5))
df["Transmission"].value_counts().plot(kind="bar")
plt.title("Transmission Distribution")
plt.xlabel("Transmission Type")
plt.ylabel("Number of Cars")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("reports/transmission_distribution.png")
plt.show()

# 6. Selling Price Chart
plt.figure(figsize=(8, 5))
plt.hist(df["Selling_Price"], bins=20, edgecolor="black")
plt.title("Selling Price Distribution")
plt.xlabel("Selling Price (Lakhs)")
plt.ylabel("Number of Cars")
plt.tight_layout()
plt.savefig("reports/selling_price_distribution.png")
plt.show()

# 7. Car Age Analysis
df["Car_Age"] = 2026 - df["Year"]

plt.figure(figsize=(8, 5))
plt.scatter(df["Car_Age"], df["Selling_Price"])
plt.title("Car Age vs Selling Price")
plt.xlabel("Car Age (Years)")
plt.ylabel("Selling Price (Lakhs)")
plt.tight_layout()
plt.savefig("reports/car_age_vs_selling_price.png")
plt.show()

# 8. Prepare Features and Target
X = df.drop(["Car_Name", "Selling_Price"], axis=1)
y = df["Selling_Price"]

# Convert text columns into numeric columns
X = pd.get_dummies(X, drop_first=True, dtype=int)

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())

# 9. Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

print("\nData Preparation Completed Successfully!")
