-- Data checks for the shop database. Each one lists the wrong rows: an empty result means the data is good.
-- The tests in tests/db read this file; the word after "check:" is the name of the check.

-- check: duplicate_emails
SELECT LOWER(email) AS email, COUNT(*) AS customers
FROM customers
GROUP BY LOWER(email)
HAVING COUNT(*) > 1;

-- check: orders_without_customer
SELECT o.id
FROM orders o
LEFT JOIN customers c ON c.id = o.customer_id
WHERE c.id IS NULL;

-- check: orders_without_items
SELECT o.id
FROM orders o
WHERE NOT EXISTS (SELECT 1 FROM order_items i WHERE i.order_id = o.id);

-- check: total_differs_from_items
SELECT o.id, o.total, ROUND(SUM(i.quantity * i.price), 2) AS items_total
FROM orders o
JOIN order_items i ON i.order_id = o.id
GROUP BY o.id, o.total
HAVING ABS(o.total - SUM(i.quantity * i.price)) > 0.005;

-- check: shipped_before_ordered
SELECT id, created_on, shipped_on
FROM orders
WHERE shipped_on < created_on;
