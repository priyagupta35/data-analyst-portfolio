-- Q8 demand variability across observed item-days; zero-mean items are separately labeled.
WITH v AS(SELECT item_id,AVG(sold_qty) mean_daily,STDDEV_SAMP(sold_qty) sd_daily FROM retail_inventory.v_daily GROUP BY 1)
SELECT *,sd_daily/NULLIF(mean_daily,0) demand_cv,CASE WHEN mean_daily=0 THEN 'Z_zero' WHEN sd_daily/mean_daily<=.5 THEN 'X_stable' WHEN sd_daily/mean_daily<=1 THEN 'Y_variable' ELSE 'Z_volatile' END xyz_class FROM v;
