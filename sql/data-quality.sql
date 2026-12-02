-- This query retrieves all orders that do not have a corresponding customer in the customers table. It uses a LEFT JOIN to combine the orders and customers tables based on the customer_id, and then filters the results to only include orders where the customer_id does not exist in the customers table (i.e., c.id IS NULL).
SELECT o.*
FROM orders AS o
LEFT JOIN customers AS c
    ON o.customer_id = c.id
WHERE c.id IS NULL;
-- This query retrieves all customers that have duplicate email addresses in the customers table. It groups the results by email and counts the occurrences of each email address, filtering to only include those with more than one occurrence (i.e., duplicates).
SELECT
    email,
    COUNT(*) AS occurrences
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;
-- This query retrieves all order items that have a quantity less than or equal to zero, which may indicate an error in the data. It selects all columns from the order_items table and filters the results to only include rows where the quantity is less than or equal to zero.
SELECT *
FROM order_items
WHERE quantity <= 0;
-- This query retrieves all products that have a stock value less than zero, which may indicate an error in the data. It selects all columns from the products table and filters the results to only include rows where the stock is less than zero.
SELECT *
FROM products
WHERE stock < 0;
-- This query retrieves all orders that do not have any corresponding order items in the order_items table. It uses a LEFT JOIN to combine the orders and order_items tables based on the order_id, and then filters the results to only include orders where there are no matching order items (i.e., oi.order_id IS NULL).
SELECT o.*
FROM orders AS o
LEFT JOIN order_items AS oi
    ON o.id = oi.order_id
WHERE oi.order_id IS NULL;