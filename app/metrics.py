
import sqlite3
import time
from app.database import DB_PATH


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_metrics_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS performance_metrics (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            total_orders INTEGER DEFAULT 0,
            successful_orders INTEGER DEFAULT 0,
            failed_orders INTEGER DEFAULT 0,
            total_processing_time REAL DEFAULT 0
        )
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO performance_metrics (id)
        VALUES (1)
    """)

    connection.commit()
    connection.close()


def record_success(start_time):
    elapsed = time.perf_counter() - start_time

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE performance_metrics
        SET total_orders = total_orders + 1,
            successful_orders = successful_orders + 1,
            total_processing_time = total_processing_time + ?
        WHERE id = 1
    """, (elapsed,))

    connection.commit()
    connection.close()


def record_failure():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE performance_metrics
        SET total_orders = total_orders + 1,
            failed_orders = failed_orders + 1
        WHERE id = 1
    """)

    connection.commit()
    connection.close()


def get_metrics():
    connection = get_connection()
    cursor = connection.cursor()

    # Get actual successful orders from the orders database
    cursor.execute("SELECT COUNT(*) FROM orders")
    successful_orders = cursor.fetchone()[0]

    # Get recorded failures and processing measurements
    cursor.execute("""
        SELECT failed_orders,
               total_processing_time,
               successful_orders
        FROM performance_metrics
        WHERE id = 1
    """)

    row = cursor.fetchone()
    connection.close()

    failed_orders = row[0]
    processing_time = row[1]
    measured_successful_orders = row[2]

    total_orders = successful_orders + failed_orders

    average_time = (
        processing_time / measured_successful_orders
        if measured_successful_orders > 0 else 0
    )

    return {
        "total_orders": total_orders,
        "successful_orders": successful_orders,
        "failed_orders": failed_orders,
        "total_processing_time": round(processing_time, 6),
        "average_processing_time": round(average_time, 6)
    }


create_metrics_table()
