import mysql.connector
import pandas as pd


# Load dataset
df = pd.read_csv("data/processed/master_ecommerce_features.csv")

# Convert NaN to NULL
df = df.astype(object).where(pd.notnull(df), None)

print("Dataset loaded:", df.shape)


connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="ai_ecommerce"
)

cursor = connection.cursor()


# Create table
create_table = """

CREATE TABLE ecommerce_sales(

order_id VARCHAR(50),
customer_id VARCHAR(50),
order_status VARCHAR(50),
order_purchase_timestamp DATETIME,
customer_city VARCHAR(100),
customer_state VARCHAR(20),

product_id VARCHAR(50),
seller_id VARCHAR(50),

price DECIMAL(10,2),
freight_value DECIMAL(10,2),

product_category_name_english VARCHAR(100),

payment_type VARCHAR(30),
payment_value DECIMAL(10,2),

review_score INT,

Revenue DECIMAL(10,2),
Delivery_Days INT,

Purchase_Year INT,
Purchase_Month VARCHAR(20),
Purchase_Quarter INT,
Purchase_Day INT,
Week_Day VARCHAR(20),

High_Value_Order VARCHAR(10)

)

"""


cursor.execute(create_table)

print("Table created successfully!")


# Insert query

insert_query = """

INSERT INTO ecommerce_sales(

order_id,
customer_id,
order_status,
order_purchase_timestamp,
customer_city,
customer_state,
product_id,
seller_id,
price,
freight_value,
product_category_name_english,
payment_type,
payment_value,
review_score,
Revenue,
Delivery_Days,
Purchase_Year,
Purchase_Month,
Purchase_Quarter,
Purchase_Day,
Week_Day,
High_Value_Order

)

VALUES
(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
 %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
 %s,%s)

"""


count = 0


for _, row in df.iterrows():

    values = (

        row["order_id"],
        row["customer_id"],
        row["order_status"],
        row["order_purchase_timestamp"],
        row["customer_city"],
        row["customer_state"],
        row["product_id"],
        row["seller_id"],
        row["price"],
        row["freight_value"],
        row["product_category_name_english"],
        row["payment_type"],
        row["payment_value"],
        row["review_score"],
        row["Revenue"],
        row["Delivery_Days"],
        row["Purchase_Year"],
        row["Purchase_Month"],
        row["Purchase_Quarter"],
        row["Purchase_Day"],
        row["Week_Day"],
        row["High_Value_Order"]

    )


    cursor.execute(insert_query, values)

    count += 1


    if count % 1000 == 0:
        print(count, "rows inserted")


connection.commit()


print(count, "rows imported successfully!")


cursor.close()
connection.close()

print("Connection closed!")