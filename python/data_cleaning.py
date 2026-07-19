import pandas as pd

# Load datasets
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
order_items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")
reviews = pd.read_csv("data/raw/olist_order_reviews_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
categories = pd.read_csv("data/raw/product_category_name_translation.csv")
sellers = pd.read_csv("data/raw/olist_sellers_dataset.csv")
geolocation = pd.read_csv("data/raw/olist_geolocation_dataset.csv")

print("All datasets loaded successfully!")

# Remove duplicates
customers.drop_duplicates(inplace=True)
orders.drop_duplicates(inplace=True)
order_items.drop_duplicates(inplace=True)
payments.drop_duplicates(inplace=True)
reviews.drop_duplicates(inplace=True)
products.drop_duplicates(inplace=True)
categories.drop_duplicates(inplace=True)
sellers.drop_duplicates(inplace=True)

# Convert date columns
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col])

# Merge category names
products = products.merge(
    categories,
    on="product_category_name",
    how="left"
)

# Merge all tables
master = orders.merge(customers, on="customer_id", how="left")
master = master.merge(order_items, on="order_id", how="left")
master = master.merge(products, on="product_id", how="left")
master = master.merge(payments, on="order_id", how="left")
master = master.merge(reviews, on="order_id", how="left")
master = master.merge(sellers, on="seller_id", how="left")

# Feature Engineering
master["Revenue"] = master["price"] + master["freight_value"]

master["Delivery_Days"] = (
    master["order_delivered_customer_date"] -
    master["order_purchase_timestamp"]
).dt.days

master["Purchase_Year"] = master["order_purchase_timestamp"].dt.year
master["Purchase_Month"] = master["order_purchase_timestamp"].dt.month_name()

# Save cleaned dataset
master.to_csv("data/processed/master_ecommerce.csv", index=False)
print("Master dataset created successfully!")
print(master.head())
print(master.shape)