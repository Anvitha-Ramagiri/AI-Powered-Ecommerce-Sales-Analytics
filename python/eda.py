import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# Load Dataset
# ==============================

df = pd.read_csv("data/processed/master_ecommerce_features.csv")

print("=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

print("\nShape of Dataset:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

print("\nDataset Information:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

# ==============================
# Total Revenue
# ==============================

print("\nTotal Revenue")
print(round(df["Revenue"].sum(), 2))

# ==============================
# Total Orders
# ==============================

print("\nTotal Orders")
print(df["order_id"].nunique())

# ==============================
# Total Customers
# ==============================

print("\nTotal Customers")
print(df["customer_id"].nunique())

# ==============================
# Average Order Value
# ==============================

print("\nAverage Order Value")
print(round(df["Revenue"].mean(), 2))

# ==============================
# Average Delivery Days
# ==============================

print("\nAverage Delivery Days")
print(round(df["Delivery_Days"].mean(), 2))

# ==============================
# Average Review Score
# ==============================

print("\nAverage Review Score")
print(round(df["review_score"].mean(), 2))


#Charts

#Top 10 Product Categories by Revenue
category = df.groupby("product_category_name_english")["Revenue"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
category.plot(kind="bar")
plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/top_categories.png", dpi=300)
plt.close()

# Revenue by State
state = df.groupby("customer_state")["Revenue"].sum().sort_values(ascending=False)

plt.figure(figsize=(10,6))
state.plot(kind="bar")
plt.title("Revenue by State")
plt.xlabel("State")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("images/revenue_state.png", dpi=300)
plt.close()

# Top 10 Cities by Revenue
city = df.groupby("customer_city")["Revenue"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
city.plot(kind="bar")
plt.title("Top 10 Cities")
plt.tight_layout()
plt.savefig("images/top_cities.png", dpi=300)
plt.close()

# Top 10 Sellers
seller = df.groupby("seller_id")["Revenue"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
seller.plot(kind="bar")
plt.title("Top Sellers")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("images/top_sellers.png", dpi=300)
plt.close()

# Payment Methods
payment = df["payment_type"].value_counts()

plt.figure(figsize=(7,7))
payment.plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Payment Methods")
plt.savefig("images/payment_methods.png", dpi=300)
plt.close()

# Review Score Distribution
review = df["review_score"].value_counts().sort_index()

plt.figure(figsize=(8,5))
review.plot(kind="bar")
plt.title("Review Score Distribution")
plt.savefig("images/review_distribution.png", dpi=300)
plt.close()

# Monthly Revenue Trend
month = df.groupby("Purchase_Month")["Revenue"].sum()

plt.figure(figsize=(12,5))
month.plot(marker="o")
plt.grid(True)
plt.title("Monthly Revenue")
plt.savefig("images/monthly_revenue.png", dpi=300)
plt.close()


# Quarterly Revenue
quarter = df.groupby("Purchase_Quarter")["Revenue"].sum()

plt.figure(figsize=(6,4))
quarter.plot(kind="bar")
plt.title("Quarterly Revenue")
plt.savefig("images/quarterly_revenue.png", dpi=300)
plt.close()

# Revenue by Weekday
weekday = df.groupby("Week_Day")["Revenue"].sum()

plt.figure(figsize=(8,5))
weekday.plot(kind="bar")
plt.title("Revenue by Weekday")
plt.savefig("images/revenue_weekday.png", dpi=300)
plt.close()

# Delivery Days Histogram
plt.figure(figsize=(8,5))
plt.hist(df["Delivery_Days"].dropna(), bins=30)
plt.title("Delivery Days")
plt.xlabel("Days")
plt.ylabel("Orders")
plt.savefig("images/delivery_days.png", dpi=300)
plt.close()

# High Value Orders
high = df["High_Value_Order"].value_counts()

plt.figure(figsize=(6,4))
high.plot(kind="bar")
plt.title("High Value Orders")
plt.savefig("images/high_value_orders.png", dpi=300)
plt.close()

# Top 10 Customers
customer = df.groupby("customer_id")["Revenue"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
customer.plot(kind="bar")
plt.title("Top Customers")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("images/top_customers.png", dpi=300)
plt.close() 

# Price Distribution
plt.figure(figsize=(8,5))
plt.hist(df["price"], bins=30)
plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.savefig("images/price_distribution.png", dpi=300)
plt.close()

# Freight Value Distribution
plt.figure(figsize=(8,5))
plt.hist(df["freight_value"], bins=30)
plt.title("Freight Value Distribution")
plt.xlabel("Freight Value")
plt.ylabel("Frequency")
plt.savefig("images/freight_distribution.png", dpi=300)
plt.close()

# Correlation Matrix
numeric = df.select_dtypes(include="number")

corr = numeric.corr()

plt.figure(figsize=(10,8))
plt.imshow(corr)
plt.colorbar()

plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
plt.yticks(range(len(corr.columns)), corr.columns)

plt.title("Correlation Matrix")
plt.tight_layout()
plt.savefig("images/correlation_matrix.png", dpi=300)
plt.show()
plt.close()

# ==============================
# Save Business Summary
# ==============================

summary = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Orders",
        "Total Customers",
        "Average Revenue",
        "Average Delivery Days",
        "Average Review Score"
    ],
    "Value": [
        df["Revenue"].sum(),
        df["order_id"].nunique(),
        df["customer_id"].nunique(),
        df["Revenue"].mean(),
        df["Delivery_Days"].mean(),
        df["review_score"].mean()
    ]
})

summary.to_csv("reports/business_summary.csv", index=False)

print("\nBusiness Summary saved successfully!")
print("\nEDA Completed Successfully!")