import mysql.connector
from dotenv import load_dotenv
import time
import os

load_dotenv()

mysql_user = os.getenv("DB_USER")
mysql_password = os.getenv("DB_PASSWORD")
mysql_host = os.getenv("DB_HOST")
mysql_database = os.getenv("DB_NAME")


def get_connection():
    for i in range(10):
        try:
            conn = mysql.connector.connect(
                user=mysql_user,
                password=mysql_password,
                host=mysql_host,
                database=mysql_database,
                port=3306
            )
            print("Connected to DB ✅")
            return conn
        except Exception as e:
            print(f"DB not ready... retrying ({i})")
            time.sleep(3)

    raise Exception("Could not connect to DB")


def open_connection():
    cnx = get_connection()
    cursor = cnx.cursor()
    return cnx, cursor

def close_connection(cnx, cursor):
    cnx.close()
    cursor.close()


# Query Function
def queryFunc(query, cnx, cursor, params=None):

    cursor.execute(query, params or ())

    if query.strip().lower().startswith(("select", "show")):
        return cursor.fetchall()

    cnx.commit()
    return None


def database_initializer(cnx, cursor):
    queryFunc("DROP TABLE IF EXISTS Customers, Orders, Products, Shipment", cnx, cursor)
    queryFunc("""
    CREATE TABLE IF NOT EXISTS sales.Customers (
        CustomerID VARCHAR(30) PRIMARY KEY,
        CustomerName VARCHAR(100),
        Segment VARCHAR(30)
        )
    """, cnx, cursor)

    queryFunc("""
    CREATE TABLE IF NOT EXISTS sales.Orders (
        OrderID VARCHAR(30),
        CustomerID VARCHAR(30),
        ProductID VARCHAR(30),
        price DECIMAL(10, 2)
    )
    """, cnx, cursor)

    queryFunc("""
    CREATE TABLE IF NOT EXISTS sales.Products (
        ProductID VARCHAR(30) PRIMARY KEY,
        Category VARCHAR(100),
        Subcategory VARCHAR(30),    
        ProductName TEXT
    )
    """, cnx, cursor)

    queryFunc("""
    CREATE TABLE IF NOT EXISTS sales.Shipment (
        OrderID VARCHAR(30) PRIMARY KEY,
        OrderDate DATE,
        ShipDate DATE,
        ShipMode VARCHAR(30),
        CustomerID VARCHAR(30),
        Country VARCHAR(30),
        City VARCHAR(30),
        State VARCHAR(30),
        PostalCode VARCHAR(10),
        Region VARCHAR(30),
        TotalPrice DECIMAL(10, 2)
    )
    """, cnx, cursor)

def insert_customers(customer_id, customer_name, segment, cnx, cursor):
    queryFunc("""
        INSERT IGNORE INTO Customers (CustomerID, CustomerName, Segment)
        VALUES (%s, %s, %s)
    """, cnx, cursor, (customer_id, customer_name, segment))


def insert_orders(order_id, customer_id, product_id, price, cnx, cursor):
    queryFunc("""
        INSERT IGNORE INTO Orders (OrderID, CustomerID, ProductID, price)
        VALUES (%s, %s, %s, %s)
    """, cnx, cursor, (order_id, customer_id, product_id, price))


def insert_products(product_id, category, subcategory, product_name, cnx, cursor):
    queryFunc("""
        INSERT IGNORE INTO Products (ProductID, Category, Subcategory, ProductName)
        VALUES (%s, %s, %s, %s)
    """, cnx, cursor, (product_id, category, subcategory, product_name))


def insert_shipment(order_id, order_date, ship_date, ship_mode,
                    customer_id, country, city, state,
                    postal_code, region, total_price, cnx, cursor):

    queryFunc("""
        INSERT IGNORE INTO Shipment
        (OrderID, OrderDate, ShipDate, ShipMode, CustomerID,
         Country, City, State, PostalCode, Region, TotalPrice)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, cnx, cursor, (order_id, order_date, ship_date, ship_mode,
          customer_id, country, city, state,
          postal_code, region, total_price))
