-- Q5 stock below minimum shelf target (indicator, not proof of lost demand)
SELECT item_id,COUNT(*) days,COUNT(*) FILTER(WHERE stock_qty<min_stock) low_display_days,AVG(stock_qty) avg_eod_stock,MAX(stock_qty) peak_stock FROM retail_inventory.v_daily GROUP BY 1 ORDER BY low_display_days DESC;
-- Q6 monthly sales and stock summary
SELECT date_trunc('month',the_date)::date month,AVG(stock_qty) avg_eod_stock,SUM(sold_qty) units_sold FROM retail_inventory.v_daily GROUP BY 1 ORDER BY 1;
