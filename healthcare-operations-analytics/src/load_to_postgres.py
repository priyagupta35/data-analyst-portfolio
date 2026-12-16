"""Load cleaned appointment records into the PostgreSQL table.

Set DATABASE_URL, e.g. postgresql+psycopg://user:password@localhost:5432/analytics
Run schema.sql once before this script.
"""
import os
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed/appointments_clean.csv"
COLUMNS = [
    "appointment_id", "patient_id", "gender", "scheduled_at", "appointment_at",
    "age", "neighbourhood", "scholarship", "hypertension", "diabetes",
    "alcoholism", "handicap_source_value", "sms_received", "no_show",
    "lead_time_days", "appointment_weekday", "scheduled_weekday",
    "appointment_month", "age_band", "negative_lead_time",
]


def main() -> None:
    url = os.environ.get("DATABASE_URL")
    if not url:
        raise EnvironmentError("Set DATABASE_URL before running the loader.")
    if not DATA.exists():
        raise FileNotFoundError("Run src/prepare_data.py first.")
    df = pd.read_csv(DATA)
    df = df[COLUMNS].copy()
    df["scheduled_at"] = pd.to_datetime(df["scheduled_at"], utc=True)
    df["appointment_at"] = pd.to_datetime(df["appointment_at"], utc=True)
    engine = create_engine(url)
    with engine.begin() as conn:
        conn.exec_driver_sql("TRUNCATE TABLE healthcare_appointments")
        df.to_sql("healthcare_appointments", conn, if_exists="append",
                  index=False, method="multi", chunksize=1000)
    print(f"Loaded {len(df):,} appointments into healthcare_appointments.")


if __name__ == "__main__":
    main()
