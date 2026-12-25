-- A small shop database with mistakes planted in it, so that the checks in checks.sql have something to find.
-- Standard SQL: the same file runs in MySQL and in SQLite (the tests use SQLite, nothing to install).
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(80)
);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    status VARCHAR(20) NOT NULL,
    total DECIMAL(10, 2) NOT NULL,
    created_on DATE NOT NULL,
    shipped_on DATE
);
CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product VARCHAR(50) NOT NULL,
    quantity INTEGER NOT NULL,
    price DECIMAL(10, 2) NOT NULL
);

INSERT INTO customers (id, name, email) VALUES
    (1, 'Asha Verma', 'asha@example.com'),
    (2, 'Ravi Kumar', 'ravi@example.com'),
    (3, 'Ravi K', 'RAVI@example.com'),      -- mistake: same e-mail as customer 2
    (4, 'Meera Shah', 'meera@example.com');

INSERT INTO orders (id, customer_id, status, total, created_on, shipped_on) VALUES
    (101, 1, 'SHIPPED', 39.98, '2026-11-02', '2026-11-04'),
    (102, 2, 'SHIPPED', 29.99, '2026-11-05', '2026-11-03'),  -- mistake: shipped before it was ordered
    (103, 9, 'NEW', 9.99, '2026-11-06', NULL),               -- mistake: customer 9 does not exist
    (104, 4, 'NEW', 50.00, '2026-11-07', NULL),              -- mistake: the items add up to 25.98
    (105, 4, 'NEW', 0.00, '2026-11-08', NULL);               -- mistake: an order without items

INSERT INTO order_items (id, order_id, product, quantity, price) VALUES
    (1, 101, 'Backpack', 1, 29.99),
    (2, 101, 'Bike Light', 1, 9.99),
    (3, 102, 'Backpack', 1, 29.99),
    (4, 103, 'Bike Light', 1, 9.99),
    (5, 104, 'Bolt T-Shirt', 1, 15.99),
    (6, 104, 'Bike Light', 1, 9.99);
