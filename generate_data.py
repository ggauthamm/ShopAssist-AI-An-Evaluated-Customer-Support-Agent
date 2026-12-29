import sqlite3
import random
from datetime import date, timedelta

# customers = ["CUST001", "CUST002", "CUST003"]

# print(random.choice(customers))

def generate_data():

    connection = sqlite3.connect("orders.db")
    cursor = connection.cursor()

    customers = [
        f"CUST{i:03d}" for i in range(1,101)
    ]
    names = ["Alex", "Rahul", "John", "Priya", "Sam"]

    customer_records = []

    for i in range(1, 101):
        customer_id = f"CUST{i:03d}"
        name = random.choice(names)
        email = f"user{i}@gmail.com"

        customer_records.append((
            customer_id,
            name,
            email
        ))

    cursor.executemany("""
        INSERT OR IGNORE INTO customers
        (customer_id, name, email)
        VALUES (?, ?, ?)
    """, customer_records)

    products = [
        "iPhone 15",
        "Samsung S24",
        "MacBook Air",
        "AirPods",
        "iPad"
    ]

    statuses = [
        "Processing",
        "Shipped",
        "Delivered",
        "Cancelled"
    ]

    orders = []

    for i in range(1,501):
        order_id = f"ORD{i:03d}"

        customer_id = random.choice(customers)
        product = random.choice(products)
        status = random.choice(statuses)
        damaged = random.choice([0, 1])

        days_ago = random.randint(0, 365)
        order_date = date.today() - timedelta(days=days_ago)

        orders.append((
            order_id,
            product,
            status,
            damaged,
            customer_id,
            order_date.isoformat()
        ))

    cursor.executemany("""
        INSERT OR IGNORE INTO orders
        (order_id, product, status, damaged, customer_id,order_date)
        VALUES (?, ?, ?, ?, ?, ?)
    """, orders)

    date_updates = []

    for order in orders:
        if order[0] not in ["ORD101", "ORD102", "ORD103"]:
            date_updates.append((
                order[5],
                order[0]
            ))

    cursor.executemany("""
        UPDATE orders
        SET order_date = ?
        WHERE order_id = ?
    """,date_updates)

    connection.commit()
    connection.close()

    print("Orders inserted successfully!")

    print("Total customers:", len(customer_records))
    print(customer_records[:5])

generate_data()

