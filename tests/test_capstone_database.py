import pytest


@pytest.mark.xfail(
    reason="Four order items have quantities below 1",
    strict=True,
)
def test_order_item_quantity_is_at_least_one(db):
    cursor = db.cursor()

    cursor.execute("""
    SELECT *
    FROM order_items
    WHERE quantity < 1 OR quantity IS NULL;
    """)

    rows = cursor.fetchall()

    assert len(rows) == 0


def test_no_product_has_negative_stock(db):
    cursor = db.cursor()

    cursor.execute("""
    SELECT *
    FROM products
    WHERE stock < 0;
    """)

    rows = cursor.fetchall()

    assert len(rows) == 0
