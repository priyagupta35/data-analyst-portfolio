"""Clean and profile the Medical Appointment No Shows dataset.

Expected input:
  data/raw/KaggleV2-May-2016.csv
Outputs:
  data/processed/appointments_clean.csv
  outputs/kpi_summary.csv
  outputs/no_show_by_lead_time.csv
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "KaggleV2-May-2016.csv"
PROCESSED = ROOT / "data" / "processed"
OUTPUTS = ROOT / "outputs"


def main() -> None:
    if not RAW.exists():
        raise FileNotFoundError(
            f"Dataset not found: {RAW}\nDownload it from the Kaggle link in README.md."
        )

    df = pd.read_csv(RAW)
    required = {
        "PatientId", "AppointmentID", "Gender", "ScheduledDay",
        "AppointmentDay", "Age", "Neighbourhood", "Scholarship",
        "Hipertension", "Diabetes", "Alcoholism", "Handcap",
        "SMS_received", "No-show",
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing expected columns: {sorted(missing)}")

    df = df.rename(columns={
        "PatientId": "patient_id",
        "AppointmentID": "appointment_id",
        "Gender": "gender",
        "ScheduledDay": "scheduled_at",
        "AppointmentDay": "appointment_at",
        "Age": "age",
        "Neighbourhood": "neighbourhood",
        "Scholarship": "scholarship",
        "Hipertension": "hypertension",
        "Diabetes": "diabetes",
        "Alcoholism": "alcoholism",
        "Handcap": "handicap_source_value",
        "SMS_received": "sms_received",
        "No-show": "no_show_source",
    })

    df["scheduled_at"] = pd.to_datetime(df["scheduled_at"], errors="coerce", utc=True)
    df["appointment_at"] = pd.to_datetime(df["appointment_at"], errors="coerce", utc=True)
    for col in ["age", "scholarship", "hypertension", "diabetes", "alcoholism",
                "handicap_source_value", "sms_received"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["no_show"] = df["no_show_source"].astype(str).str.strip().str.lower().map(
        {"yes": 1, "no": 0}
    )
    df["lead_time_days"] = (
        df["appointment_at"].dt.floor("D") - df["scheduled_at"].dt.floor("D")
    ).dt.days
    df["appointment_weekday"] = df["appointment_at"].dt.day_name()
    df["scheduled_weekday"] = df["scheduled_at"].dt.day_name()
    df["appointment_month"] = df["appointment_at"].dt.to_period("M").astype(str)
    df["age_band"] = pd.cut(
        df["age"], bins=[-1, 17, 29, 44, 59, 74, 120],
        labels=["0-17", "18-29", "30-44", "45-59", "60-74", "75+"],
    ).astype("string")

    # Keep one row per appointment; retain first source row and report duplicates.
    duplicate_count = int(df["appointment_id"].duplicated(keep="first").sum())
    df = df.drop_duplicates(subset=["appointment_id"], keep="first")
    valid = df[
        df["appointment_id"].notna()
        & df["appointment_at"].notna()
        & df["no_show"].notna()
        & df["age"].between(0, 110)
    ].copy()
    valid["negative_lead_time"] = valid["lead_time_days"] < 0
    valid["lead_time_band"] = pd.cut(
        valid["lead_time_days"],
        bins=[-1, 0, 3, 7, 14, 30, 60, 3650],
        labels=["Same day", "1-3 days", "4-7 days", "8-14 days",
                "15-30 days", "31-60 days", "Over 60 days"],
    ).astype("string")

    PROCESSED.mkdir(parents=True, exist_ok=True)
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    valid.to_csv(PROCESSED / "appointments_clean.csv", index=False)

    total = len(valid)
    no_shows = int(valid["no_show"].sum())
    summary = pd.DataFrame([
        {"metric": "valid_appointments", "value": total},
        {"metric": "no_shows", "value": no_shows},
        {"metric": "no_show_rate", "value": no_shows / total if total else 0},
        {"metric": "duplicate_appointment_rows_removed", "value": duplicate_count},
        {"metric": "negative_lead_time_rows", "value": int(valid["negative_lead_time"].sum())},
    ])
    summary.to_csv(OUTPUTS / "kpi_summary.csv", index=False)

    lead = (valid[valid["lead_time_days"] >= 0]
            .groupby("lead_time_band", observed=True)
            .agg(appointments=("appointment_id", "nunique"),
                 no_shows=("no_show", "sum"),
                 no_show_rate=("no_show", "mean"))
            .reset_index())
    lead.to_csv(OUTPUTS / "no_show_by_lead_time.csv", index=False)
    print(f"Processed {total:,} appointments; removed {duplicate_count:,} duplicate rows.")
    print(f"No-show rate: {no_shows / total:.2%}" if total else "No valid appointments.")


if __name__ == "__main__":
    main()
