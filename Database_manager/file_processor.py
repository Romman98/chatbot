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
else:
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
    customer_id = row["Customer ID"]
    customer_name = row["Customer Name"]
    segment = row["Segment"]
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

def date_converter(date):
    day = date.split("/")[0]
    month = date.split("/")[1]
    year = date.split("/")[2]
    
    new_date = f"{year}-{month}-{day}"
    return new_date
    

for _, row in df.drop_duplicates("Order ID").iterrows():
    order_id = str(row["Order ID"])

    order_date =  date_converter(row["Order Date"]) # dd.mm.yyyy
    ship_date =  date_converter(row["Ship Date"]) # dd.mm.yyyy
    

    insert_shipment(
        order_id,
        order_date,
        ship_date,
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

