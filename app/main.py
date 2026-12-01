import time
import logging
from app.metrics import record_success, record_failure, get_metrics
from fastapi.responses import FileResponse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.engine import process_order
from app.database import create_table, save_order, get_all_orders
app = FastAPI(title="Business Automation System")

logging.basicConfig(
    filename="business_automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Create database table
create_table()


class Order(BaseModel):
    product: str
    category: str
    quantity: int
    unit_price: float


@app.get("/")
def home():
    return {"message": "Business Automation System is running"}

@app.get("/form")
def order_form():
    return FileResponse("app/index.html")

@app.get("/dashboard")
def dashboard():
    return FileResponse("app/dashboard.html")

@app.post("/orders")
def create_order(order: Order):
    start_time = time.perf_counter()
    try:
        # Convert input into dictionary
        order_data = order.model_dump()

        # Apply business rules
        processed_order = process_order(order_data)

        # Save processed order
        order_id = save_order(processed_order)
        record_success(start_time)
        logger.info(
    "Order %s processed successfully: %s",
    order_id,
    processed_order["product"]
)
        return {
            "message": "Order processed successfully",
            "order_id": order_id,
            "processed_order": processed_order
        }

    except ValueError as error:
        record_failure()
        logger.warning("Order processing failed: %s", error)

        raise HTTPException(
            status_code = 400,
            detail=str(error)
        )
@app.get("/metrics")
def performance_metrics():
    return get_metrics()

@app.get("/orders")
def get_orders():
    return get_all_orders()

