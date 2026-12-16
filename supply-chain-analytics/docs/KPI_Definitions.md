# KPI definitions

- Units sold: sum of daily sold_qty over the selected dates.
- Average daily demand: mean sold_qty across observed item-days, including observed zero-sales days.
- Coefficient of variation: sample standard deviation / mean demand; undefined when mean is zero.
- Low-stock days: observed days with closing stock below master min_stock; a planning signal, not proof of unmet demand.
- ABC: cumulative share of consumption value only if an appropriate unit-cost basis exists; otherwise state the chosen proxy.
- XYZ: demand variability classes based on coefficient of variation and declared cutoffs.
- Stockout rate, inventory value/turnover, supplier on-time rate: unavailable unless appropriate stockout, unit cost/COGS, or PO/receipt fields are found.
