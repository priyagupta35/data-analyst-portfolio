"""Load cleaned customer records into PostgreSQL.

Set DATABASE_URL, e.g. postgresql+psycopg://user:password@localhost:5432/analytics
Run schema.sql once before this script.
"""
import os
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed/customers_clean.csv"
COLUMNS = [
    "customer_id", "gender", "senior_citizen", "partner", "dependents",
    "tenure", "phone_service", "multiple_lines", "internet_service",
    "online_security", "online_backup", "device_protection", "tech_support",
    "streaming_tv", "streaming_movies", "contract_type", "paperless_billing",
    "payment_method", "monthly_charges", "total_charges", "churn",
    "tenure_band", "monthly_charge_exposure", "total_charges_missing",
]


def main() -> None:
    url = os.environ.get("DATABASE_URL")
    if not url:
        raise EnvironmentError("Set DATABASE_URL before running the loader.")
    if not DATA.exists():
        raise FileNotFoundError("Run src/prepare_data.py first.")
    df = pd.read_csv(DATA)
    df = df[COLUMNS].copy()
    engine = create_engine(url)
    with engine.begin() as conn:
        conn.exec_driver_sql("TRUNCATE TABLE subscription_customers")
        df.to_sql("subscription_customers", conn, if_exists="append",
                  index=False, method="multi", chunksize=1000)
    print(f"Loaded {len(df):,} customers into subscription_customers.")


if __name__ == "__main__":
    main()
