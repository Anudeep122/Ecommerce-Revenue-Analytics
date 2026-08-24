-- Olist Brazilian E-Commerce — PostgreSQL schema
-- Run this BEFORE loading cleaned CSVs (see scripts/load_to_postgres.py)

DROP TABLE IF EXISTS order_reviews CASCADE;
DROP TABLE IF EXISTS order_payments CASCADE;
DROP TABLE IF EXISTS order_items CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS category_translation CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS sellers CASCADE;
DROP TABLE IF EXISTS customers CASCADE;

CREATE TABLE customers (
    customer_id              VARCHAR PRIMARY KEY,  -- order-level id (Olist quirk)
    customer_unique_id       VARCHAR NOT NULL,     -- person-level id for retention/CLV
    customer_zip_code_prefix VARCHAR,
    customer_city            VARCHAR,
    customer_state           CHAR(2)
);
CREATE INDEX idx_customers_unique ON customers (customer_unique_id);

CREATE TABLE sellers (
    seller_id                VARCHAR PRIMARY KEY,
    seller_zip_code_prefix   VARCHAR,
    seller_city              VARCHAR,
    seller_state             CHAR(2)
);

CREATE TABLE products (
    product_id                 VARCHAR PRIMARY KEY,
    product_category_name      VARCHAR,
    product_name_length        INT,
    product_description_length INT,
    product_photos_qty         INT,
    product_weight_g           NUMERIC,
    product_length_cm          NUMERIC,
    product_height_cm          NUMERIC,
    product_width_cm           NUMERIC
);

CREATE TABLE category_translation (
    product_category_name         VARCHAR PRIMARY KEY,
    product_category_name_english VARCHAR NOT NULL
);

CREATE TABLE orders (
    order_id                      VARCHAR PRIMARY KEY,
    customer_id                   VARCHAR NOT NULL REFERENCES customers(customer_id),
    order_status                  VARCHAR NOT NULL,
    order_purchase_timestamp      TIMESTAMP,
    order_approved_at             TIMESTAMP,
    order_delivered_carrier_date  TIMESTAMP,
    order_delivered_customer_date TIMESTAMP,
    order_estimated_delivery_date TIMESTAMP
);
CREATE INDEX idx_orders_customer ON orders (customer_id);
CREATE INDEX idx_orders_purchase ON orders (order_purchase_timestamp);
CREATE INDEX idx_orders_status ON orders (order_status);

CREATE TABLE order_items (
    order_id            VARCHAR NOT NULL REFERENCES orders(order_id),
    order_item_id       INT NOT NULL,
    product_id          VARCHAR NOT NULL REFERENCES products(product_id),
    seller_id           VARCHAR NOT NULL REFERENCES sellers(seller_id),
    shipping_limit_date TIMESTAMP,
    price               NUMERIC(12, 2) NOT NULL,
    freight_value       NUMERIC(12, 2) NOT NULL,
    PRIMARY KEY (order_id, order_item_id)
);

CREATE TABLE order_payments (
    order_id             VARCHAR NOT NULL REFERENCES orders(order_id),
    payment_sequential   INT NOT NULL,
    payment_type         VARCHAR,
    payment_installments INT,
    payment_value        NUMERIC(12, 2),
    PRIMARY KEY (order_id, payment_sequential)
);

CREATE TABLE order_reviews (
    review_id               VARCHAR NOT NULL,
    order_id                VARCHAR NOT NULL REFERENCES orders(order_id),
    review_score            INT CHECK (review_score BETWEEN 1 AND 5),
    review_comment_title    TEXT,
    review_comment_message  TEXT,
    review_creation_date    TIMESTAMP,
    review_answer_timestamp TIMESTAMP
);
CREATE INDEX idx_reviews_order ON order_reviews (order_id);
