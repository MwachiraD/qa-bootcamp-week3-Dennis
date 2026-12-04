import pytest
@pytest.mark.xfail(
    strict=True,
    reason="Known data-integrity defect: three orders reference non-existent customers."
    )
def test_every_order_has_a_customer(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT o.*
        FROM orders AS o
        LEFT JOIN customers AS c ON o.customer_id = c.id
        WHERE c.id IS NULL
    """)

    orders = cursor.fetchall()

    assert len(orders) == 0, "There are orders without associated customers."

def test_product_stock_is_not_negative(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT *
        FROM products
        WHERE stock < 0
    """)

    products = cursor.fetchall()

    assert len(products) == 0, "Products with negative stock were found."


