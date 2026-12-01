
import time
from app.engine import process_order

TOTAL_ORDERS = 1000

start_time = time.perf_counter()

successful = 0
failed = 0

for i in range(TOTAL_ORDERS):

    order = {
        "product": f"Product-{i}",
        "category": "Electronics",
        "quantity": 2,
        "unit_price": 50000
    }

    try:
        process_order(order)
        successful += 1

    except ValueError:
        failed += 1

end_time = time.perf_counter()

total_time = end_time - start_time

average_time = total_time / TOTAL_ORDERS

print("\n----- PERFORMANCE REPORT -----")
print("Total orders:", TOTAL_ORDERS)
print("Successful:", successful)
print("Failed:", failed)
print("Total execution time:", round(total_time, 4), "seconds")
print("Average time per order:", round(average_time, 6), "seconds")
print("Orders per second:", round(TOTAL_ORDERS / total_time, 2))
