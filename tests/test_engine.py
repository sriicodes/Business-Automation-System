
import pytest
from app.engine import process_order


def sample_order():
    return {
        "product": "Laptop",
        "category": "Electronics",
        "quantity": 2,
        "unit_price": 50000
    }


def test_electronics_rule():
    result = process_order(sample_order())

    assert result["tax_rate"] == 18
    assert result["warehouse"] == "W2"
    assert result["approval_level"] == "Manager"


def test_total_calculation():
    result = process_order(sample_order())

    assert result["subtotal"] == 100000
    assert result["tax_amount"] == 18000
    assert result["total_amount"] == 118000


def test_clothing_rule():
    order = sample_order()
    order["category"] = "Clothing"

    result = process_order(order)

    assert result["tax_rate"] == 12
    assert result["warehouse"] == "W1"


def test_groceries_rule():
    order = sample_order()
    order["category"] = "Groceries"

    result = process_order(order)

    assert result["tax_rate"] == 5


def test_unknown_category():
    order = sample_order()
    order["category"] = "Toys"

    with pytest.raises(ValueError):
        process_order(order)


def test_zero_quantity():
    order = sample_order()
    order["quantity"] = 0

    with pytest.raises(ValueError):
        process_order(order)


def test_negative_price():
    order = sample_order()
    order["unit_price"] = -100

    with pytest.raises(ValueError):
        process_order(order)


def test_invalid_quantity_type():
    order = sample_order()
    order["quantity"] = "two"

    with pytest.raises(ValueError):
        process_order(order)


def test_negative_quantity():
    order = sample_order()
    order["quantity"] = -5

    with pytest.raises(ValueError):
        process_order(order)


def test_missing_category():
    order = sample_order()
    del order["category"]

    with pytest.raises(ValueError):
        process_order(order)
