# E-commerce Order Fulfilment & Revenue Analysis

## Business problem

Assess order cancellations, payment mix, product-category sales, customer repeat behavior, geographic differences and delivery reliability using the Olist marketplace dataset (2016–2018).

## Data and honest scope

See [dataset setup](data/README.md). The source has order lifecycle timestamps, order statuses, payment records, line items, product categories and customer state. It does **not** record COD/RTO or returns. Item price is gross item value; do not call it profit or net revenue. See [data dictionary](docs/Data_Dictionary.md) and [limitations](docs/Limitations.md).

## Reproduction

1. Download/unzip the data into `data/raw/`.
2. Create a virtual environment; install `requirements.txt`.
3. Run `python src/prepare_data.py` to validate keys and create order/item analysis extracts.
4. Load tables using `sql/00_schema.sql`, then run numbered query files in PostgreSQL.
5. Open and run `notebooks/01_ecommerce_analysis.ipynb` from the repository root.
6. Follow `excel/README.md` and `powerbi/README.md` to create the workbook and Power BI report.

## KPI definitions

Orders are distinct `order_id`; cancellation rate is canceled orders divided by all orders. On-time delivery is delivered orders meeting the estimated date divided by delivered orders with both dates. AOV is delivered item price divided by delivered order count. Child tables are aggregated to order grain before joining to avoid multiplying item revenue by payment rows.

## Results

No measured results are claimed until the source files are analyzed. Use the profiling output and notebook before writing specific recommendations.
