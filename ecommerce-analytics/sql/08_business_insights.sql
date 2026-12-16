-- Q15 regional revenue rank and value per delivered order
WITH r AS(SELECT customer_state,SUM(price) revenue,COUNT(DISTINCT order_id) orders FROM ecommerce.orders JOIN ecommerce.customers USING(customer_id) JOIN ecommerce.order_items USING(order_id) WHERE order_status='delivered' GROUP BY 1)
SELECT *,revenue/NULLIF(orders,0) revenue_per_order,RANK() OVER(ORDER BY revenue DESC) revenue_rank FROM r ORDER BY revenue_rank;
-- Q16 CTE/subquery pattern for status share; validate denominators before presentation
WITH s AS(SELECT order_status,COUNT(*) n FROM ecommerce.orders GROUP BY 1) SELECT order_status,n,100.0*n/NULLIF(SUM(n) OVER(),0) share_pct FROM s ORDER BY n DESC;
