
import sqlite3


# Step 1: Create database and insert sample orders
def initialize_db():
    connection = sqlite3.connect("orders.db")

    try:
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id TEXT PRIMARY KEY,
                product TEXT,
                status TEXT,
                damaged INTEGER,
                customer_id TEXT DEFAULT 'CUST001',
                order_date TEXT DEFAULT '2026-12-10',

                FOREIGN KEY (customer_id) 
                REFERENCES customers(customer_id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS return_requests (
                request_id TEXT PRIMARY KEY,
                order_id TEXT NOT NULL,
                customer_id TEXT NOT NULL,
                reason TEXT NOT NULL,
                evidence TEXT,
                verification_status TEXT DEFAULT 'Pending',

                FOREIGN KEY (order_id) REFERENCES orders(order_id),
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS refunds (
                refund_id INTEGER PRIMARY KEY AUTOINCREMENT,
                request_id TEXT NOT NULL UNIQUE,
                refund_status TEXT NOT NULL,
                refund_date TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (request_id) REFERENCES return_requests(request_id)
            )
        """)
        # Check existing database columns
        cursor.execute("PRAGMA table_info(orders)") #pragmatic information..i.e returns the design of the table w sl no etc..where second column is field name.
        columns = [column[1] for column in cursor.fetchall()]

        # Add missing columns
        if "customer_id" not in columns:
            cursor.execute("""
                ALTER TABLE orders
                ADD COLUMN customer_id TEXT DEFAULT 'CUST001'
            """)

        if "order_date" not in columns:
            cursor.execute("""
                ALTER TABLE orders
                ADD COLUMN order_date TEXT DEFAULT '2026-12-10'
            """)

        # Sample orders
        orders = [
            ("ORD101", "iPhone 15", "Delivered", 1, "CUST001", "2026-12-10"),
            ("ORD102", "Samsung S24", "Shipped", 0, "CUST002", "2026-12-12"),
            ("ORD103", "MacBook Air", "Delivered", 0, "CUST001", "2026-12-14"),
            ("ORD104", "AirPods", "Delivered", 0, "CUST003", "2026-12-15")
        ]
        cursor.executemany("""
            INSERT OR IGNORE INTO orders
            (order_id, product, status, damaged, customer_id, order_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, orders)

        connection.commit()

    finally:
        connection.close()


# Step 2: Retrieve one order using its ID
def get_order_by_id(order_id,customer_id):
    connection = sqlite3.connect("orders.db")

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM orders WHERE order_id = ? AND customer_id = ?",
            (order_id,customer_id)
        )

        result = cursor.fetchone()

        if result is None:
            return "Order not found"

        return {
            "order_id": result[0],
            "product": result[1],
            "status": result[2],
            "damaged": result[3],
            "customer_id": result[4],
            "order_date": result[5]
        }

    finally:
        connection.close()

def get_orders_by_customer(customer_id):
    connection = sqlite3.connect("orders.db")
    
    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT * FROM orders where customer_id = ?",
            (customer_id,)
        )
        result = cursor.fetchall()

        return result
    finally:
        connection.close()

if __name__ == "__main__":
    initialize_db()