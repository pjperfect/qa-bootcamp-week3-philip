import pytest


@pytest.mark.xfail(
    reason="Three orders reference nonexistent customers",
    strict=True,
)
def test_every_order_has_a_customer(db):
    cursor = db.cursor()

    cursor.execute("""
    SELECT o.id, o.customer_id
    FROM orders o
    LEFT JOIN customers c ON o.customer_id = c.id
    WHERE c.id IS NULL;
""")

    rows = cursor.fetchall()

    assert len(rows) == 0


@pytest.mark.xfail(
    reason="Two duplicate customer email groups exist",
    strict=True,
)
def test_no_two_customers_share_an_email_address(db):
    cursor = db.cursor()

    cursor.execute("""
    SELECT email, COUNT(*) AS occurrences
    FROM customers
    WHERE email IS NOT NULL
    GROUP BY email
    HAVING COUNT(*) > 1;
""")

    rows = cursor.fetchall()

    assert len(rows) == 0
