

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


def test_no_duplicate_customer_emails(db):
    cursor = db.cursor()
    cursor.execute("""
    SELECT email, COUNT(*) AS occurrences
    FROM customers
    GROUP BY email
    HAVING COUNT(*) > 1;
    """)
    duplicates = cursor.fetchall()
    assert len(duplicates) == 0, "There are duplicate customer emails."