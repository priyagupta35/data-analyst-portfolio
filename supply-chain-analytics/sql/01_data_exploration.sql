-- Q1 coverage, item and day counts
SELECT MIN(the_date) first_day,MAX(the_date) last_day,COUNT(*) item_days,COUNT(DISTINCT item_id) items,COUNT(DISTINCT the_date) dates FROM retail_inventory.sales_data;
-- Q2 missingness and invalid values
SELECT COUNT(*) FILTER(WHERE sold_qty IS NULL) missing_sales,COUNT(*) FILTER(WHERE stock_qty IS NULL) missing_stock,COUNT(*) FILTER(WHERE sold_qty<0) negative_sales,COUNT(*) FILTER(WHERE stock_qty<0) negative_stock FROM retail_inventory.sales_data;
SELECT COUNT(*) orphan_item_days FROM retail_inventory.sales_data s LEFT JOIN retail_inventory.master_data m USING(item_id) WHERE m.item_id IS NULL;
