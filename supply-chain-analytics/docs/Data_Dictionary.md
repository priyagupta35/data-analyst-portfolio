# Data dictionary

Publisher schema: `sales_data.csv` has item_id, the_date, sold_qty and stock_qty (item/day grain). `master_data.csv` has item id/name/unit, order_qty, transport_qty, min_stock, max_stock, item_prio, storage_cost and mhd (item grain). Source files use `;` delimiter and `,` decimal separator. Validate actual downloaded headers with the preparation script before importing.
