# import and connecting to Sqlite
import sqlite3

conn = sqlite3.connect("database/sales.db")
cursor = conn.cursor()


# drop anything if exits
cursor.execute("DROP TABLE IF EXISTS Orders")
cursor.execute("DROP TABLE IF EXISTS Sales")
cursor.execute("DROP TABLE IF EXISTS Items")
cursor.execute("DROP TABLE IF EXISTS Customer")


# creating table with the mentioned relationa and structure
cursor.execute("""
CREATE TABLE IF NOT EXISTS Customer (
    customer_id INTEGER PRIMARY KEY,
    age INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Sales (
    sales_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Items (
    item_id INTEGER PRIMARY KEY,
    item_name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Orders (
    order_id INTEGER PRIMARY KEY,
    sales_id INTEGER,
    item_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY (sales_id) REFERENCES Sales(sales_id),
    FOREIGN KEY (item_id) REFERENCES Items(item_id)
)
""")

# inserting records to the above tables
cursor.executemany(
    "INSERT INTO Customer VALUES (?, ?)",
    [
        (101, 21),
        (102, 23),
        (103, 35),
        (104, 40)  ]
)

cursor.executemany(
    "INSERT INTO Items VALUES (?, ?)",
    [
        (1, 'coke'),
        (2, 'pepsi'),
        (3, 'fanta')
    ]
)

cursor.executemany(
    "INSERT INTO Sales VALUES (?, ?)",
    [
        (1, 101),
        (2, 101),
        (3, 102),
        (4, 103)
    ]
)

cursor.executemany(
    "INSERT INTO Orders VALUES (?, ?, ?, ?)",
    [
        (1, 1, 1, 5),
        (2, 2, 1, 5),
        (3, 3, 1, 1),
        (4, 3, 2, 1),
        (5, 3, 3, 1),
        (6, 4, 3, 1),
        (7, 4, 3, 1)
    ]
)

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print("Tables:", cursor.fetchall())

#closeing connection
conn.commit()
conn.close()


