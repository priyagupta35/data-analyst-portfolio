-- Q9 mean daily demand and minimum-stock threshold comparison.
WITH d AS(SELECT item_id,AVG(sold_qty) avg_daily_demand,STDDEV_SAMP(sold_qty) sd_daily_demand,AVG(stock_qty) avg_stock FROM retail_inventory.v_daily GROUP BY 1)
SELECT d.*,m.min_stock,CASE WHEN avg_stock<min_stock THEN 'Review replenishment' ELSE 'At/above min stock on average' END signal FROM d JOIN retail_inventory.master_data m USING(item_id) ORDER BY avg_daily_demand DESC;
-- Reorder scenario only: ROP = average daily demand * assumed lead time + z * daily SD * SQRT(assumed lead time).
-- Set lead time, service level, ordering cost and holding cost as visible user inputs in the workbook; they are not source observations.
