-- Q5 monthly orders and Q6 cancellations
SELECT date_trunc('month',order_purchase_timestamp)::date month,order_status,COUNT(*) orders FROM ecommerce.orders GROUP BY 1,2 ORDER BY 1,2;
SELECT date_trunc('month',order_purchase_timestamp)::date month,COUNT(*) FILTER(WHERE order_status='canceled') cancelled,COUNT(*) total,100.0*COUNT(*) FILTER(WHERE order_status='canceled')/NULLIF(COUNT(*),0) cancel_pct FROM ecommerce.orders GROUP BY 1 ORDER BY 1;
