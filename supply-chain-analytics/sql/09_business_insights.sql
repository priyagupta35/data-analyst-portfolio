-- Q10 item-month demand; Q11 monthly average stock; Q12 item demand and stock ranking
SELECT item_id,date_trunc('month',the_date)::date month,SUM(sold_qty) units,AVG(stock_qty) avg_stock FROM retail_inventory.v_daily GROUP BY 1,2 ORDER BY 2,3 DESC;
SELECT date_trunc('month',the_date)::date month,AVG(stock_qty) avg_eod_stock FROM retail_inventory.v_daily GROUP BY 1 ORDER BY 1;
SELECT item_id,AVG(stock_qty) avg_stock,AVG(sold_qty) avg_daily_demand FROM retail_inventory.v_daily GROUP BY 1 ORDER BY avg_stock DESC;
-- Q13 ABC-XYZ requires joining documented classifications by item_id; see 05 and 06.
-- Q14 below-minimum share
SELECT item_id,COUNT(*) FILTER(WHERE stock_qty<min_stock)::numeric/NULLIF(COUNT(*),0) below_min_share FROM retail_inventory.v_daily GROUP BY 1 ORDER BY 2 DESC;
-- Q15 days above maximum shelf stock
SELECT item_id,COUNT(*) FILTER(WHERE stock_qty>max_stock) above_max_days,COUNT(*) total_days FROM retail_inventory.v_daily GROUP BY 1 ORDER BY 2 DESC;
