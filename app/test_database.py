from app.database import create_table, save_order
from app.engine import process_order

create_table()

order = {
    "product": "Laptop",
    "category": "Electronics",
    "quantity": 2,
    "unit_price": 50000
}

processed_order = process_order(order)

order_id = save_order(processed_order)

print("Order saved successfully!")
print("Order ID:", order_id)
