from database_manager import database_initializer
import boto3
import pandas as pd
from io import StringIO # allows me to treat the string as a file
from database_manager import *
import time


s3 = boto3.client(
    "s3",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1",
    endpoint_url="http://localstack:4566"    
)



for i in range(10):
    try:
        response = s3.get_object(
        Bucket="sales-bucket",
        Key="sales.csv"
        )
        print("Connected to S3")
        break
    except Exception as e:
        print(f"S3 not ready... retrying ({i})")
        time.sleep(10)

    raise Exception("Could not connect to S3")


content = response["Body"].read().decode("utf-8")


df = pd.read_csv(StringIO(content))
df["Postal Code"] = df["Postal Code"].fillna(0)

order_sales = {}

cnx, cursor = open_connection()
database_initializer(cnx, cursor)

print("Inserting data into DB...")

for _, row in df.iterrows():
    order_id = row["Order ID"]
    order_date = row["Order Date"]
    ship_date = row["Ship Date"]
    ship_mode = row["Ship Mode"]
    customer_id = row["Customer ID"]
    customer_name = row["Customer Name"]
    segment = row["Segment"]
    country = row["Country"]
    city = row["City"]
    state = row["State"]
    postal_code = row["Postal Code"]
    region = row["Region"]
    product_id = row["Product ID"]
    category = row["Category"]
    subcategory = row["Sub-Category"]
    product_name = row["Product Name"]
    sales = row["Sales"]


    insert_customers(customer_id, customer_name, segment, cnx, cursor)
    insert_orders(order_id, customer_id, product_id, sales, cnx, cursor)
    insert_products(product_id, category, subcategory, product_name, cnx, cursor)

    
    order_id = row["Order ID"]
    sales = row["Sales"]

    if order_id in order_sales:
        order_sales[order_id] += sales
    else:
        order_sales[order_id] = sales

print("Inserting shipment data into DB...")

for _, row in df.drop_duplicates("Order ID").iterrows():
    order_id = str(row["Order ID"])

    insert_shipment(
        order_id,
        row["Order Date"],
        row["Ship Date"],
        row["Ship Mode"],
        row["Customer ID"],
        row["Country"],
        row["City"],
        row["State"],
        row["Postal Code"],
        row["Region"],
        order_sales.get(order_id, 0),
        cnx,
        cursor
    )

close_connection(cnx, cursor)
