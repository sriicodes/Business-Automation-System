
import app.database as database


def test_create_table(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database, "DB_PATH", tmp_path / "test.db"
    )

    database.create_table()

    assert database.DB_PATH.exists()


def test_save_and_retrieve_order(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database, "DB_PATH", tmp_path / "test.db"
    )

    database.create_table()

    order = {
        "product": "Laptop",
        "category": "Electronics",
        "quantity": 2,
        "unit_price": 50000,
        "tax_rate": 18,
        "warehouse": "W2",
        "approval_level": "Manager",
        "subtotal": 100000,
        "tax_amount": 18000,
        "total_amount": 118000
    }

    order_id = database.save_order(order)

    result = database.get_order_by_id(order_id)

    assert result["product"] == "Laptop"
    assert result["total_amount"] == 118000


def test_order_count(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database, "DB_PATH", tmp_path / "test.db"
    )

    database.create_table()

    assert database.get_order_count() == 0
