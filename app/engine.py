
import json
from pathlib import Path


# Load business rules
RULES_FILE = Path(__file__).parent / "rules.json"

with open(RULES_FILE, "r") as file:
    BUSINESS_RULES = json.load(file)


def process_order(order):
    """
    Process an order using predefined business rules.
    """

    # Get product category
    category = order.get("category")

    # Check whether category exists
    if category not in BUSINESS_RULES:
        raise ValueError(f"Unknown product category: {category}")

    # Get rules for the category
    rules = BUSINESS_RULES[category]

    # Read order details
    quantity = order.get("quantity")
    unit_price = order.get("unit_price")

    # Validate quantity
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        raise ValueError("Quantity must be a positive integer")

    # Validate price
    if not isinstance(unit_price, (int, float)) or isinstance(unit_price, bool) or unit_price < 0:
        raise ValueError("Unit price must be a non-negative number")

    # Automatically populate dependent fields
    order["tax_rate"] = rules["tax_rate"]
    order["warehouse"] = rules["warehouse"]
    order["approval_level"] = rules["approval_level"]

    # Calculate total amount
    subtotal = quantity * unit_price
    tax_amount = subtotal * rules["tax_rate"] / 100

    order["subtotal"] = round(subtotal, 2)
    order["tax_amount"] = round(tax_amount, 2)
    order["total_amount"] = round(subtotal + tax_amount, 2)

    return order
