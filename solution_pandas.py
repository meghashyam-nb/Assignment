import sqlite3
import pandas as pd

conn = sqlite3.connect("database/sales.db")

customers = pd.read_sql("SELECT * FROM Customer", conn)
sales = pd.read_sql("SELECT * FROM Sales", conn)
orders = pd.read_sql("SELECT * FROM Orders", conn)
items = pd.read_sql("SELECT * FROM Items", conn)

df = customers.merge(sales, on="customer_id") \
              .merge(orders, on="sales_id") \
              .merge(items, on="item_id")

df = df[df["age"].between(18, 35)]

result = (
    df.groupby(["customer_id", "age", "item_name"])["quantity"]
      .sum()
      .reset_index()
)

result = result[result["quantity"] > 0]

result.columns = ["Customer", "Age", "Item", "Quantity"]

result.to_csv(
    "output/pandas_output.csv",
    sep=";",
    index=False
)

conn.close()
