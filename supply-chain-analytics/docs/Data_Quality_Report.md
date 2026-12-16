# Data quality report template

After obtaining source files, record actual rows, columns, date range, item count, duplicate item/date keys, missing and negative sales/stock, orphan items, master-data duplicates, and out-of-range stocks. `src/prepare_data.py` prints initial row and duplicate counts; extend the report with computed null and logical checks before claiming data quality.
