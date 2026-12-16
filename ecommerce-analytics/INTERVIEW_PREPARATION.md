# Interview preparation — Olist e-commerce

Use actual notebook outputs when answering numerical questions. Never memorize an unrun number.

## Two-minute STAR explanation

**Situation:** A marketplace wants to understand cancellations, payment patterns and delivery performance. **Task:** Build a reproducible analysis from linked order, payment, item and customer tables. **Action:** I checked table grain and keys, aggregated item and payment children separately to avoid duplicated totals, defined denominator-aware KPIs, and analyzed monthly, category, customer and regional patterns in PostgreSQL and Python. **Result:** The workflow produces validated evidence and a prioritized investigation list; I report no impact claim until an operational change is measured. The source lacks explicit returns and COD/RTO events, which I disclose.

## SQL (20)

1. What is the grain of orders? One row per order_id.
2. Why composite key for items? An order can contain several line items; order_id + order_item_id identifies one line.
3. Why aggregate items before joining payments? Both are one-to-many; direct join multiplies line prices by payment rows.
4. INNER vs LEFT JOIN? INNER retains matching records; LEFT preserves all left-side records and exposes missing matches.
5. What does `COUNT(DISTINCT order_id)` solve? Prevents counting an order repeatedly when a child table has multiple rows.
6. How is cancellation rate defined? Canceled order count divided by all orders in the same cohort.
7. Why `NULLIF` in a ratio? Avoids division-by-zero errors and returns null when denominator is zero.
8. Why retain null delivery dates? They can indicate an order did not reach delivery; null is not zero days.
9. What is a CTE used for here? Name intermediate one-row-per-order aggregates for readable, safer joins.
10. How does `LAG` help? Compares a monthly value with the prior month.
11. What is `NTILE` doing? Splits ranked customers into approximately equal-sized spend groups.
12. Why use a view? Reuse a documented order-level analytical shape.
13. How would you find orphans? LEFT JOIN child to parent and filter missing parent key.
14. How check duplicate primary keys? Group by key and count groups with count > 1.
15. Why use date_trunc? Consistent month buckets for time-series aggregation.
16. How compare payment methods? Aggregate payment type at order and method grain; state that mixed-tender orders can count under several methods.
17. How optimize the work? Filter early, aggregate before joins, select needed columns, index join/date keys after examining plans.
18. How validate SQL? Compare equivalent Python groupings and reconciliation totals on the same grain/filter.
19. Why could payment and item values differ? Freight, vouchers, installments, adjustments, or coverage differences; investigate rather than assume error.
20. Can SQL prove a payment type causes cancellation? No; this is observational and may be confounded.

## Excel (10)

1. What does a PivotTable do? Summarizes source rows interactively by chosen fields.
2. Why Power Query? Repeatable import, type conversion and refresh steps.
3. When use XLOOKUP? Map category/item keys to labels with a clear not-found result.
4. Why prefer SUMIFS? Sum values under several criteria such as month and status.
5. How use COUNTIFS? Count qualifying orders while keeping denominator filters visible.
6. Why data validation? Keep status or date scenario inputs within known options.
7. Conditional formatting use? Highlight late delivery or missing key exceptions.
8. What-if analysis? Change a grace-period input and recalculate on-time status.
9. How check the workbook? Match totals to SQL/Python for same date range and grain.
10. Why not manually enter KPIs? Formula-linked results refresh and remain auditable.

## Python (10)

1. Why Pandas? Table-like cleaning, joins and groupby summaries.
2. How detect duplicates? `duplicated` on the declared composite key.
3. Why parse dates? Enables month grouping and elapsed-time calculation.
4. What does `validate='one_to_one'` do? Raises if a merge violates expected grain.
5. How treat lifecycle nulls? Preserve and report them; do not impute delivery timestamps.
6. Why NumPy? Vectorized masks and numeric handling.
7. Why Seaborn/Matplotlib? Communicate distributions and trends with labeled plots.
8. How avoid leakage in a comparison? Define cohort and outcome consistently; do not claim causality.
9. What is EDA? Initial profiling and visualization to check distributions, patterns and data issues.
10. How validate a KPI? Recompute independently in SQL using matching filters.

## Power BI (10)

1. Why separate order and item facts? They have different grains.
2. What is a star schema? Facts connect to shared descriptive dimensions through one-to-many relationships.
3. What is a DAX measure? A context-sensitive calculation evaluated in report visuals.
4. Measure vs calculated column? Measures aggregate at query time; columns are stored row-level values.
5. Why a date table? Reliable calendar filtering and time analysis.
6. What does `DIVIDE` add? Safe denominator handling.
7. What does a slicer do? Filters report context interactively.
8. How validate a card? Compare with known SQL/Python aggregate and same filters.
9. Why avoid many-to-many between facts? It can create ambiguous filters and inflated totals.
10. What dashboard limitation to disclose? No explicit returns/RTO and delivery rate excludes missing timestamps.

## Business scenarios (10)

1. Cancellations rise in a month: segment by status, payment mix, geography and source quality before recommending action.
2. A region is late: check sample size, timestamp completeness, carrier/seller dimensions and trend.
3. A category has high item value: distinguish value from profit; request cost/margin data.
4. Payment types differ: present descriptive rates and potential confounders, not causal effect.
5. AOV falls: decompose order count and item value using consistent delivered cohort.
6. Repeat share is low: verify stable customer key and full observation window.
7. Dashboard totals disagree: inspect fact grain, filter context, joins and denominator.
8. Missing delivery dates rise: report completeness as a KPI and investigate pipeline stages.
9. Management asks for RTO: explain field absence and request event-level return data.
10. How improve study? Add costs, refund/return status, carrier events and richer customer/order context.
