-- Q1 statuses and Q2 period/key profile
SELECT order_status,COUNT(*) orders FROM ecommerce.orders GROUP BY 1 ORDER BY 2 DESC;
SELECT MIN(order_purchase_timestamp)::date,MAX(order_purchase_timestamp)::date,COUNT(*),COUNT(DISTINCT order_id) FROM ecommerce.orders;
-- Q3 payment types; order can use multiple types
SELECT payment_type,COUNT(DISTINCT order_id) orders,SUM(payment_value) value FROM ecommerce.order_payments GROUP BY 1 ORDER BY 3 DESC;
SELECT COUNT(*) orphan_item_rows FROM ecommerce.order_items i LEFT JOIN ecommerce.orders o USING(order_id) WHERE o.order_id IS NULL;
