# Methodology

1. Preserve raw CSVs; validate expected columns, keys, row grain and lifecycle nulls.
2. Build order-grain totals for items and payments separately, then join to one-row-per-order data.
3. Build item-grain category analysis separately. Use `customer_unique_id` for repeat customers.
4. Define every KPI denominator before computing it. Exclude undated delivered rows from delivery-rate denominator and report their count.
5. Compare SQL aggregates with the Python notebook on identical filters and grains. Do not enter guessed results in dashboards.
6. Use the observed marketplace years and Brazil context when communicating implications.
