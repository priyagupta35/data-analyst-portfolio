# Interview preparation — retail inventory

## Two-minute STAR explanation

**Situation:** Retail replenishment requires balancing availability and excess stock. **Task:** Analyze real item/day demand and closing stock from a public retail case. **Action:** I validated the item-date grain, profiled daily and monthly sales, calculated variability, compared closing stock with item shelf thresholds, and separated observed history from planning assumptions. I used SQL and Pandas and documented reproducibility. **Result:** The analysis identifies items to review after running on source files; I do not claim savings or supplier performance because the source lacks cost and supplier event data.

## SQL (20)

1. What is a fact row? One item on one observed date.
2. Why composite key? Same item appears on many dates; item_id + date identifies a snapshot.
3. What does GROUP BY month do? Rolls daily demand into monthly totals.
4. What does `STDDEV_SAMP` measure? Sample dispersion around average demand.
5. Why `NULLIF(mean,0)` for CV? CV is undefined at zero mean.
6. What is an ABC ranking? Cumulative contribution ordering, with stated cutoffs.
7. Why is monetary ABC limited? No validated acquisition unit cost is provided.
8. What is XYZ? Variability grouping often based on CV; thresholds must be documented.
9. Why include zero-sales days? They are part of observed daily demand when dates are recorded.
10. How identify low shelf stock? Compare closing stock with item minimum target, as a signal.
11. Is low stock a stockout? No, not without event or lost-demand records.
12. How check orphan items? Left join to master and filter missing item key.
13. How check unique snapshot key? Group by item/date and inspect duplicates.
14. Why a CTE? Breaks classification into readable intermediate steps.
15. How detect slow movement? Define a period and compare sales with average stock, while noting valuation limitations.
16. What is a window sum for ABC? Cumulative value share by ranked item.
17. How use CASE? Assign explicit, reviewable demand classes.
18. Can source show supplier on-time rate? No supplier or receipt events exist.
19. Why avoid joining master duplicates? It multiplies item-day rows and totals.
20. How optimize? Filter date range, aggregate at needed grain, index item/date columns and inspect explain plan.

## Excel (10)

1. What does Power Query do? Repeatable parsing and transformation of source CSVs.
2. Why decimal-comma parsing matters? Prevent numeric values loading as text or wrong scale.
3. What does AVERAGEIFS calculate? Mean demand for a selected item/condition.
4. How calculate CV? Standard deviation divided by mean, guarding zero mean.
5. Why dynamic assumptions table? Makes scenario values visible and editable.
6. What is a PivotTable useful for? Item/date summaries and quick slice comparisons.
7. What does XLOOKUP map? Item key to master attributes such as minimum stock.
8. Why conditional formatting? Flag items needing review against thresholds.
9. How scenario-test ROP? Vary lead time or Z value and observe recommendation changes.
10. How verify formulas? Cross-check a sample and aggregate against SQL/Python.

## Python (10)

1. Why Pandas? Parse CSVs and group item/day records.
2. Why `sep=';'` and `decimal=','`? Match publisher file conventions.
3. How validate grain? Check duplicated item/date pairs.
4. Why merge validate many-to-one? Ensures item master has one row per SKU.
5. What does CV say? Relative variability compared with the mean.
6. How handle missing stock? Report and investigate; do not silently impute.
7. Why retain zeros? They represent observed no-sales days.
8. What chart for monthly demand? Line plot with readable date axis.
9. How compare with SQL? Match date boundaries, null policy and aggregation grain.
10. What is a scenario? Output computed using transparent assumed inputs, not observed source data.

## Power BI (10)

1. What is fact grain? Item-date sales/stock observation.
2. Why dimension table? Provides item attributes without duplicating fact rows.
3. Why date dimension? Enables month/year filters and time comparison.
4. What is a measure? Dynamic aggregate evaluated under filters.
5. Why no stockout KPI? The source has no stockout event or lost-sales indicator.
6. What is a matrix? Cross-tabulates ABC and XYZ classes.
7. Why validate measure output? Prevent model relationship and filter errors.
8. What is filter context? Active selections that determine a measure's rows.
9. Why label scenario assumptions? They are not observed supplier parameters.
10. Which slicers? Date, item/category if source supports, and item class.

## Business scenarios (10)

1. Fast mover below min: confirm duration, supply context and shelf target first.
2. High stock/low sales: assess seasonality and expiry before reallocating.
3. CV is high: check promotions and calendar patterns before safety-stock change.
4. Asked for supplier ranking: request supplier and PO/receipt history.
5. Asked for stockout rate: request event or availability snapshots at appropriate frequency.
6. Asked for EOQ: request demand, order cost and annual holding cost.
7. Asked for inventory value: request acquisition unit cost and valuation convention.
8. Asked for warehouses: explain source only supports one store and seek location identifiers.
9. Asked for savings: compare before/after outcomes with a defined baseline; do not project from descriptive charts.
10. How improve? Add purchase orders, lead-time distributions, costs, lost sales, stockout events and multiple sites.
