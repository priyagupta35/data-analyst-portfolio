CREATE SCHEMA IF NOT EXISTS ecommerce;
CREATE TABLE IF NOT EXISTS ecommerce.orders(order_id text PRIMARY KEY,customer_id text,order_status text,order_purchase_timestamp timestamp,order_approved_at timestamp,order_delivered_carrier_date timestamp,order_delivered_customer_date timestamp,order_estimated_delivery_date timestamp);
CREATE TABLE IF NOT EXISTS ecommerce.customers(customer_id text PRIMARY KEY,customer_unique_id text,customer_zip_code_prefix text,customer_city text,customer_state text);
CREATE TABLE IF NOT EXISTS ecommerce.order_items(order_id text,order_item_id int,product_id text,seller_id text,shipping_limit_date timestamp,price numeric(12,2),freight_value numeric(12,2),PRIMARY KEY(order_id,order_item_id));
CREATE TABLE IF NOT EXISTS ecommerce.order_payments(order_id text,payment_sequential int,payment_type text,payment_installments int,payment_value numeric(12,2),PRIMARY KEY(order_id,payment_sequential));
CREATE TABLE IF NOT EXISTS ecommerce.products(product_id text PRIMARY KEY,product_category_name text,product_name_lenght int,product_description_lenght int,product_photos_qty int,product_weight_g numeric,product_length_cm numeric,product_height_cm numeric,product_width_cm numeric);
CREATE TABLE IF NOT EXISTS ecommerce.categories(product_category_name text PRIMARY KEY,product_category_name_english text);
-- Import CSVs with psql \copy. Example: \copy ecommerce.orders FROM 'data/raw/olist_orders_dataset.csv' CSV HEADER
