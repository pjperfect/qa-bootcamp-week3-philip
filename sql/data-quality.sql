-- Rule 1: Every order belongs to an existing customer.

SELECT o.id, o.customer_id
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.id
WHERE c.id IS NULL;

-- Rule 2: No two customers share an email address.

SELECT email, COUNT(*) AS occurrences
FROM customers
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;

-- Rule 3: Every order item has a quantity of at least 1.

SELECT *
FROM order_items
WHERE quantity < 1 OR quantity IS NULL;

-- Rule 4: No product has negative stock.

SELECT *
FROM products
WHERE stock < 0;

-- Rule 5: Every order has at least one item.

SELECT o.id
FROM orders o
LEFT JOIN order_items oi ON o.id = oi.order_id
WHERE oi.order_id IS NULL;

-- Rule 6: Every order total matches the sum of its items.

SELECT o.id, o.total, SUM(oi.quantity * oi.unit_price) AS calculated_total
FROM orders o
JOIN order_items oi ON o.id = oi.order_id
GROUP BY o.id, o.total
HAVING ROUND(o.total, 2) <> ROUND(SUM(oi.quantity * oi.unit_price), 2);