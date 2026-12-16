-- Q7 payment method distribution. Multiple payment rows are real payment installments/tenders.
SELECT payment_type,COUNT(DISTINCT order_id) orders,SUM(payment_value) payment_total FROM ecommerce.order_payments GROUP BY 1 ORDER BY 3 DESC;
-- Q8 compare cancellation across an order's full payment mix (one output row per order)
WITH pm AS(SELECT order_id,string_agg(DISTINCT payment_type,' + ' ORDER BY payment_type) payment_mix FROM ecommerce.order_payments GROUP BY 1)
SELECT COALESCE(payment_mix,'Unknown') payment_mix,COUNT(*) orders,COUNT(*) FILTER(WHERE order_status='canceled') cancelled,100.0*COUNT(*) FILTER(WHERE order_status='canceled')/NULLIF(COUNT(*),0) cancel_pct FROM ecommerce.orders o LEFT JOIN pm USING(order_id) GROUP BY 1 ORDER BY 2 DESC;
