# Local runbook (Windows PowerShell)

## 1. Download the source data
Download the [IBM Telco Customer Churn dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) from Kaggle and save the CSV as:

`data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`

## 2. Set up Python
From this project folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Prepare and analyze
```powershell
python src/prepare_data.py
python src/analyze.py
pytest -q
```

Review `outputs/kpi_summary.csv` and the segment CSVs before writing findings. The source's blank `TotalCharges` values are retained as missing; do not invent charges for these accounts.

## 4. PostgreSQL
Create a database named `analytics`, then run:

```powershell
psql -d analytics -f sql/schema.sql
$env:DATABASE_URL = "postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/analytics"
python src/load_to_postgres.py
psql -d analytics -f sql/analysis.sql
```

Use your own local PostgreSQL username and password. Do not commit credentials or `.env` files.

## 5. Power BI and Excel
Import `data/processed/customers_clean.csv` into Power BI. Apply `powerbi/PowerQuery.m` after changing the file path, and create measures from `powerbi/measures.dax`. Follow `docs/dashboard_spec.md` and `docs/excel_guide.md`.

## Quality gates
- Confirm one record per customer ID.
- Reconcile customer and churn totals across Python, SQL and Power BI.
- Show denominators with every churn rate.
- Describe monthly charge exposure as a snapshot measure, not annual revenue loss.
- Do not fabricate a churn trend: this dataset is a single snapshot.
