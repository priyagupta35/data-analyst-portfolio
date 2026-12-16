"""Generate churn segment tables and charts from cleaned customer data."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed/customers_clean.csv"
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"


def summarize(df: pd.DataFrame, column: str, min_n: int = 1) -> pd.DataFrame:
    result = (df.groupby(column, dropna=False)
              .agg(customers=("customer_id", "nunique"),
                   churned=("churn", "sum"),
                   churn_rate=("churn", "mean"),
                   monthly_charge_exposure=("monthly_charge_exposure", "sum"))
              .reset_index())
    return result[result.customers >= min_n].sort_values(
        "churn_rate", ascending=False
    )


def main() -> None:
    if not DATA.exists():
        raise FileNotFoundError("Run src/prepare_data.py first.")
    df = pd.read_csv(DATA)
    OUT.mkdir(exist_ok=True)
    CHARTS.mkdir(parents=True, exist_ok=True)

    for col, filename in [
        ("contract_type", "churn_by_contract.csv"),
        ("tenure_band", "churn_by_tenure.csv"),
        ("payment_method", "churn_by_payment_method.csv"),
        ("internet_service", "churn_by_internet_service.csv"),
        ("tech_support", "churn_by_tech_support.csv"),
    ]:
        summarize(df, col).to_csv(OUT / filename, index=False)

    plot = summarize(df, "contract_type").sort_values("churn_rate")
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(plot.contract_type.astype(str), plot.churn_rate)
    ax.set(title="Churn rate by contract type", xlabel="Churn rate",
           ylabel="Contract type")
    fig.tight_layout()
    fig.savefig(CHARTS / "churn_by_contract.png", dpi=160)
    plt.close(fig)

    plot = summarize(df, "tenure_band").sort_values("tenure_band")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(plot.tenure_band.astype(str), plot.churn_rate)
    ax.set(title="Churn rate by customer tenure", ylabel="Churn rate",
           xlabel="Tenure band")
    ax.tick_params(axis="x", rotation=30)
    fig.tight_layout()
    fig.savefig(CHARTS / "churn_by_tenure.png", dpi=160)
    plt.close(fig)
    print("Segment tables and charts saved under outputs/.")


if __name__ == "__main__":
    main()
