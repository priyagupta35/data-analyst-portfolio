-- Preserve lifecycle NULLs: they can mean the order never reached that stage.
CREATE OR REPLACE VIEW ecommerce.v_order_value AS
WITH it AS(SELECT order_id,SUM(price) item_revenue,SUM(freight_value) freight,COUNT(*) item_count FROM ecommerce.order_items GROUP BY 1), pa AS(SELECT order_id,SUM(payment_value) payment_value FROM ecommerce.order_payments GROUP BY 1)
SELECT o.*,c.customer_unique_id,c.customer_state,it.item_revenue,it.freight,it.item_count,pa.payment_value FROM ecommerce.orders o LEFT JOIN ecommerce.customers c USING(customer_id) LEFT JOIN it USING(order_id) LEFT JOIN pa USING(order_id);
-- Q4 compare item prices and payment values; differences are diagnostic, not automatically errors
SELECT COUNT(*) FILTER(WHERE ABS(item_revenue-payment_value)>.01) orders_with_difference,AVG(payment_value-item_revenue) avg_difference FROM ecommerce.v_order_value;
