# Retail Inventory & Demand Analysis

## Business problem

Use the Kaufland Datathon's real daily item-level sales and end-of-day inventory history to identify demand variability, stock availability, slow movement and replenishment priorities.

## Source scope

Download the two publisher-linked CSVs as described in [data/README.md](data/README.md). The source provides item constraints, item-level sales and stock snapshots. It does not provide multi-warehouse balances, suppliers or observed supplier lead-time history. Analysis therefore covers the observed single-store setting; reorder calculations that require service levels/lead time live in a separate assumptions-driven scenario sheet.

## Reproduction

Install `requirements.txt`, place source CSVs in `data/raw/`, run `python src/prepare_data.py`, load the tables using `sql/00_schema.sql`, run numbered SQL, and execute `notebooks/01_inventory_analysis.ipynb`. Workbook/report build guides are in `excel/` and `powerbi/`.

## Methods and KPI definitions

ABC uses cumulative annualized consumption value, with cutoffs configurable in the workbook; document cutoffs before interpreting classes. XYZ uses coefficient of variation (standard deviation / mean of daily units sold); zero-mean demand is separately classified. Stock below minimum display stock is a low-stock indicator, not necessarily a recorded stockout. Inventory turnover and DOH require a valued stock basis and a defined period; they are not asserted when unavailable. Reorder point, safety stock and EOQ use clearly labeled scenario inputs because the dataset lacks historical lead-time variation and ordering/holding costs.

## Results

No quantitative result is pre-populated. Run the profiling and analysis on downloaded source files before drafting findings or resume claims.
