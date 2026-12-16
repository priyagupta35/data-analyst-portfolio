-- Q9 repeat purchase segments use stable customer_unique_id, not order-scoped customer_id
WITH c AS(SELECT customer_unique_id,COUNT(*) orders FROM ecommerce.orders JOIN ecommerce.customers USING(customer_id) WHERE order_status='delivered' GROUP BY 1)
SELECT CASE WHEN orders=1 THEN '1 order' WHEN orders<=3 THEN '2-3 orders' ELSE '4+ orders' END segment,COUNT(*) customers FROM c GROUP BY 1 ORDER BY 1;
-- Q10 spend ranking; order-item grain remains the source of item revenue
WITH s AS(SELECT customer_unique_id,SUM(i.price) spend,COUNT(DISTINCT o.order_id) orders FROM ecommerce.orders o JOIN ecommerce.customers c USING(customer_id) JOIN ecommerce.order_items i USING(order_id) WHERE order_status='delivered' GROUP BY 1)
SELECT *,NTILE(4) OVER(ORDER BY spend) spend_quartile FROM s ORDER BY spend DESC;
