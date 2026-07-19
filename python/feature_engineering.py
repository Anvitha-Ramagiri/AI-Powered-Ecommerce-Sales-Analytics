import pandas as pd

# Load the cleaned master dataset
df = pd.read_csv("data/processed/master_ecommerce.csv")

print("Master dataset loaded successfully!")

# Convert purchase date to datetime
df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])

# ----------------------------
# Feature Engineering
# ----------------------------

# Revenue
df["Revenue"] = df["price"] + df["freight_value"]

# Delivery Days
df["order_delivered_customer_date"] = pd.to_datetime(
    df["order_delivered_customer_date"]
)

df["Delivery_Days"] = (
    df["order_delivered_customer_date"] -
    df["order_purchase_timestamp"]
).dt.days

# Purchase Year
df["Purchase_Year"] = df["order_purchase_timestamp"].dt.year

# Purchase Month
df["Purchase_Month"] = df["order_purchase_timestamp"].dt.month_name()

# Purchase Quarter
df["Purchase_Quarter"] = df["order_purchase_timestamp"].dt.quarter

# Purchase Day
df["Purchase_Day"] = df["order_purchase_timestamp"].dt.day

# Purchase Weekday
df["Week_Day"] = df["order_purchase_timestamp"].dt.day_name()

# High Value Order
average_revenue = df["Revenue"].mean()

df["High_Value_Order"] = df["Revenue"].apply(
    lambda x: "Yes" if x >= average_revenue else "No"
)

# Save updated dataset
df.to_csv("data/processed/master_ecommerce_features.csv", index=False)

print("Feature engineering completed successfully!")
print(df.head())
print("\nDataset Shape:", df.shape)