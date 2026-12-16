CREATE SCHEMA IF NOT EXISTS retail_inventory;
CREATE TABLE IF NOT EXISTS retail_inventory.master_data(item_id text PRIMARY KEY,item_name text,unit text,order_qty numeric,transport_qty numeric,min_stock numeric,max_stock numeric,item_prio numeric,storage_cost numeric,mhd numeric);
CREATE TABLE IF NOT EXISTS retail_inventory.sales_data(item_id text,the_date date,sold_qty numeric,stock_qty numeric,PRIMARY KEY(item_id,the_date));
-- Load normalized CSVs produced by src/prepare_data.py using psql \copy.
