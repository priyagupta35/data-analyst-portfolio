-- Q3 monthly sales; Q4 item sales leaderboard
SELECT date_trunc('month',the_date)::date month,SUM(sold_qty) units FROM retail_inventory.v_daily GROUP BY 1 ORDER BY 1;
SELECT item_id,SUM(sold_qty) units_sold,AVG(sold_qty) daily_avg FROM retail_inventory.v_daily GROUP BY 1 ORDER BY units_sold DESC;
