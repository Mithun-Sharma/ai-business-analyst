-- sample_data.sql

-- Customers
INSERT INTO customers (name, segment, city, country) VALUES
('Alice Johnson', 'Consumer', 'New York', 'USA'),
('Brian Smith', 'Corporate', 'Chicago', 'USA'),
('Clara Lee', 'Small Business', 'Toronto', 'Canada'),
('David Patel', 'Consumer', 'London', 'UK'),
('Ella Brown', 'Corporate', 'Sydney', 'Australia');

-- Products
INSERT INTO products (name, category, unit_price, cost) VALUES
('Laptop Pro 14"', 'Electronics', 1100.00, 750.00),
('Wireless Keyboard', 'Electronics', 45.00, 20.00),
('Ergonomic Chair', 'Furniture', 180.00, 110.00),
('Standing Desk', 'Furniture', 420.00, 260.00),
('Noise Cancelling Earbuds', 'Electronics', 150.00, 90.00);

-- Orders
INSERT INTO orders (customer_id, order_date, channel, status) VALUES
(1, '2024-08-01', 'Online', 'Completed'),
(2, '2024-08-03', 'Store', 'Completed'),
(3, '2024-08-05', 'Phone', 'Completed'),
(4, '2024-08-10', 'Online', 'Completed'),
(5, '2024-08-15', 'Store', 'Completed');

-- Order Items
INSERT INTO order_items (order_id, product_id, qty, unit_price, discount) VALUES
(1, 1, 1, 1100.00, 0.00), -- Alice bought Laptop
(2, 3, 2, 180.00, 0.10),  -- Brian bought Chairs
(3, 5, 1, 150.00, 0.00),  -- Clara bought Earbuds
(4, 2, 1, 45.00, 0.00),   -- David bought Keyboard
(5, 4, 1, 420.00, 0.05);  -- Ella bought Desk

-- Payments
INSERT INTO payments (order_id, amount, payment_date, method) VALUES
(1, 1100.00, '2024-08-01', 'Credit Card'),
(2, 324.00, '2024-08-03', 'Cash'),
(3, 150.00, '2024-08-05', 'PayPal'),
(4, 45.00, '2024-08-10', 'Credit Card'),
(5, 399.00, '2024-08-15', 'PayPal');
