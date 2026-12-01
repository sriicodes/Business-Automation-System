
import sqlite3
from pathlib import Path


# Database location
DB_PATH = Path(__file__).parent.parent / "orders.db"


# Establish database connection
def get_connection():
    return sqlite3.connect(DB_PATH)


# Create orders table
def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product TEXT NOT NULL,
            category TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            tax_rate REAL NOT NULL,
            warehouse TEXT NOT NULL,
            approval_level TEXT NOT NULL,
            subtotal REAL NOT NULL,
            tax_amount REAL NOT NULL,
            total_amount REAL NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Save processed order
def save_order(order):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO orders (
            product,
            category,
            quantity,
            unit_price,
            tax_rate,
            warehouse,
            approval_level,
            subtotal,
            tax_amount,
            total_amount
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        order["product"],
        order["category"],
        order["quantity"],
        order["unit_price"],
        order["tax_rate"],
        order["warehouse"],
        order["approval_level"],
        order["subtotal"],
        order["tax_amount"],
        order["total_amount"]
    ))

    connection.commit()

    order_id = cursor.lastrowid

    connection.close()

    return order_id


# Retrieve all processed orders
def get_all_orders():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM orders
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    columns = [
        "id",
        "product",
        "category",
        "quantity",
        "unit_price",
        "tax_rate",
        "warehouse",
        "approval_level",
        "subtotal",
        "tax_amount",
        "total_amount"
    ]

    return [
        dict(zip(columns, row))
        for row in rows
    ]


# Retrieve a specific order by ID
def get_order_by_id(order_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM orders WHERE id = ?",
        (order_id,)
    )

    row = cursor.fetchone()

    connection.close()

    if row is None:
        return None

    columns = [
        "id",
        "product",
        "category",
        "quantity",
        "unit_price",
        "tax_rate",
        "warehouse",
        "approval_level",
        "subtotal",
        "tax_amount",
        "total_amount"
    ]

    return dict(zip(columns, row))


# Count total stored orders
def get_order_count():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM orders")

    count = cursor.fetchone()[0]

    connection.close()

    return count
