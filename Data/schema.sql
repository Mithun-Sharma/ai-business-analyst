-- schema.sql

CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    segment VARCHAR,
    city VARCHAR,
    country VARCHAR,
    created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    category VARCHAR,
    unit_price NUMERIC NOT NULL,
    cost NUMERIC NOT NULL,
    active BOOLEAN DEFAULT true
);

CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INT REFERENCES customers(customer_id),
    order_date DATE NOT NULL,
    channel VARCHAR,
    status VARCHAR DEFAULT 'Completed'
);

CREATE TABLE order_items (
    order_item_id SERIAL PRIMARY KEY,
    order_id INT REFERENCES orders(order_id),
    product_id INT REFERENCES products(product_id),
    qty INT NOT NULL,
    unit_price NUMERIC NOT NULL,
    discount NUMERIC DEFAULT 0.0
);

CREATE TABLE payments (
    payment_id SERIAL PRIMARY KEY,
    order_id INT REFERENCES orders(order_id),
    amount NUMERIC NOT NULL,
    payment_date DATE NOT NULL,
    method VARCHAR
);
