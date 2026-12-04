def test_order_item_quantity_is_at_least_one(db):
    cursor = db.cursor()

    cursor.execute("""
    SELECT *
    FROM order_items
    WHERE quantity < 1 OR quantity IS NULL;
    """)

    rows = cursor.fetchall()

    assert len(rows) == 0
