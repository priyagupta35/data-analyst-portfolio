"""Prepare IBM Telco Customer Churn data for analysis."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
PROCESSED = ROOT / "data" / "processed"
OUTPUTS = ROOT / "outputs"


def main() -> None:
    if not RAW.exists():
        raise FileNotFoundError(
            f"Dataset not found: {RAW}\nDownload it using the link in README.md."
        )
    df = pd.read_csv(RAW)
    required = {
        "customerID", "gender", "SeniorCitizen", "Partner", "Dependents",
        "tenure", "PhoneService", "MultipleLines", "InternetService",
        "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport",
        "StreamingTV", "StreamingMovies", "Contract", "PaperlessBilling",
        "PaymentMethod", "MonthlyCharges", "TotalCharges", "Churn",
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing expected columns: {sorted(missing)}")

    df = df.rename(columns={
        "customerID": "customer_id", "SeniorCitizen": "senior_citizen",
        "Partner": "partner", "Dependents": "dependents",
        "PhoneService": "phone_service", "MultipleLines": "multiple_lines",
        "InternetService": "internet_service", "OnlineSecurity": "online_security",
        "OnlineBackup": "online_backup", "DeviceProtection": "device_protection",
        "TechSupport": "tech_support", "StreamingTV": "streaming_tv",
        "StreamingMovies": "streaming_movies", "Contract": "contract_type",
        "PaperlessBilling": "paperless_billing", "PaymentMethod": "payment_method",
        "MonthlyCharges": "monthly_charges", "TotalCharges": "total_charges",
        "Churn": "churn_source",
    })
    df["tenure"] = pd.to_numeric(df["tenure"], errors="coerce")
    df["monthly_charges"] = pd.to_numeric(df["monthly_charges"], errors="coerce")
    df["total_charges"] = pd.to_numeric(df["total_charges"], errors="coerce")
    df["churn"] = df["churn_source"].astype(str).str.strip().str.lower().map(
        {"yes": 1, "no": 0}
    )
    df = df.drop_duplicates(subset=["customer_id"], keep="first")
    df = df[
        df["customer_id"].notna()
        & df["churn"].notna()
        & df["tenure"].between(0, 120)
        & df["monthly_charges"].ge(0)
    ].copy()
    df["tenure_band"] = pd.cut(
        df["tenure"], bins=[-1, 6, 12, 24, 48, 72, 120],
        labels=["0-6 months", "7-12 months", "13-24 months",
                "25-48 months", "49-72 months", "73+ months"],
    ).astype("string")
    df["monthly_charge_exposure"] = df["monthly_charges"].where(df["churn"] == 1, 0)
    df["total_charges_missing"] = df["total_charges"].isna()

    PROCESSED.mkdir(parents=True, exist_ok=True)
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED / "customers_clean.csv", index=False)

    n = len(df)
    churned = int(df["churn"].sum())
    pd.DataFrame([
        {"metric": "valid_customers", "value": n},
        {"metric": "churned_customers", "value": churned},
        {"metric": "churn_rate", "value": churned / n if n else 0},
        {"metric": "monthly_charge_exposure", "value": df.loc[df.churn.eq(1), "monthly_charges"].sum()},
        {"metric": "customers_with_missing_total_charges", "value": int(df["total_charges"].isna().sum())},
    ]).to_csv(OUTPUTS / "kpi_summary.csv", index=False)

    segment = (df.groupby("contract_type", dropna=False)
               .agg(customers=("customer_id", "nunique"),
                    churned=("churn", "sum"),
                    churn_rate=("churn", "mean"),
                    monthly_charge_exposure=("monthly_charge_exposure", "sum"))
               .reset_index())
    segment.to_csv(OUTPUTS / "churn_by_contract.csv", index=False)
    print(f"Processed {n:,} customers; churn rate: {churned / n:.2%}" if n
          else "No valid customers.")


if __name__ == "__main__":
    main()
