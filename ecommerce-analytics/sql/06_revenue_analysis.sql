-- Q11 category item value. Never join payment rows before summing item prices.
SELECT COALESCE(t.product_category_name_english,p.product_category_name,'Unknown') category,SUM(i.price) item_revenue,COUNT(DISTINCT i.order_id) orders FROM ecommerce.order_items i JOIN ecommerce.orders o USING(order_id) LEFT JOIN ecommerce.products p USING(product_id) LEFT JOIN ecommerce.categories t USING(product_category_name) WHERE o.order_status='delivered' GROUP BY 1 ORDER BY 2 DESC;
-- Q12 monthly delivered item value, AOV and previous-month comparison
WITH im AS(SELECT order_id,SUM(price) value FROM ecommerce.order_items GROUP BY 1), m AS(SELECT date_trunc('month',order_purchase_timestamp)::date month,SUM(value) revenue,COUNT(*) orders FROM ecommerce.orders JOIN im USING(order_id) WHERE order_status='delivered' GROUP BY 1)
SELECT *,revenue/NULLIF(orders,0) aov,LAG(revenue) OVER(ORDER BY month) prior_month FROM m ORDER BY month;
