"""Generate segment tables and charts from the cleaned appointment data."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed/appointments_clean.csv"
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"


def summarize(df: pd.DataFrame, column: str, min_n: int = 1) -> pd.DataFrame:
    result = (df.groupby(column, dropna=False)
              .agg(appointments=("appointment_id", "nunique"),
                   no_shows=("no_show", "sum"),
                   no_show_rate=("no_show", "mean"))
              .reset_index())
    return result[result.appointments >= min_n].sort_values(
        "no_show_rate", ascending=False
    )


def main() -> None:
    if not DATA.exists():
        raise FileNotFoundError("Run src/prepare_data.py first.")
    df = pd.read_csv(DATA, parse_dates=["appointment_at"])
    OUT.mkdir(exist_ok=True)
    CHARTS.mkdir(parents=True, exist_ok=True)

    for col, filename in [
        ("appointment_weekday", "no_show_by_weekday.csv"),
        ("age_band", "no_show_by_age_band.csv"),
        ("neighbourhood", "no_show_by_neighbourhood.csv"),
        ("sms_received", "no_show_by_sms.csv"),
    ]:
        summarize(df, col, min_n=100 if col == "neighbourhood" else 1).to_csv(
            OUT / filename, index=False
        )

    lead = df[df.lead_time_days >= 0]
    lead_summary = summarize(lead, "lead_time_band")
    lead_summary.to_csv(OUT / "no_show_by_lead_time.csv", index=False)

    plot = summarize(df, "appointment_weekday").sort_values("appointment_weekday")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(plot.appointment_weekday, plot.no_show_rate)
    ax.set(title="No-show rate by appointment weekday",
           ylabel="No-show rate", xlabel="Weekday")
    ax.tick_params(axis="x", rotation=30)
    fig.tight_layout()
    fig.savefig(CHARTS / "no_show_by_weekday.png", dpi=160)
    plt.close(fig)

    plot = lead_summary.sort_values("lead_time_band")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(plot.lead_time_band.astype(str), plot.no_show_rate)
    ax.set(title="No-show rate by appointment lead time",
           ylabel="No-show rate", xlabel="Lead-time band")
    ax.tick_params(axis="x", rotation=30)
    fig.tight_layout()
    fig.savefig(CHARTS / "no_show_by_lead_time.png", dpi=160)
    plt.close(fig)
    print("Segment tables and charts saved under outputs/.")


if __name__ == "__main__":
    main()
