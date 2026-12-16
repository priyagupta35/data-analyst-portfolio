# Local runbook (Windows PowerShell)

## 1. Download the source data
Open the [Kaggle Medical Appointment No Shows dataset](https://www.kaggle.com/datasets/joniarroba/noshowappointments), download the CSV, and save it as:

`data/raw/KaggleV2-May-2016.csv`

Create the folders if they do not exist. Do not rename the source columns.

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

Expected outputs are created under `data/processed/` and `outputs/`. Review `outputs/kpi_summary.csv` and the segment CSVs before writing any findings.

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
Import `data/processed/appointments_clean.csv` into Power BI. Apply `powerbi/PowerQuery.m` after changing the file path, and create measures from `powerbi/measures.dax`. Follow `docs/dashboard_spec.md` and `docs/excel_guide.md`.

## Quality gates
- Confirm unique appointment IDs and inspect removed duplicates.
- Inspect negative lead times separately; do not silently recode them.
- Compare the Power BI card totals with `outputs/kpi_summary.csv`.
- Treat SMS results as associations, not causal effects.
