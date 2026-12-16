"""Lightweight tests for core churn feature definitions."""
import pandas as pd


def test_churn_mapping():
    source = pd.Series(["Yes", "No", "YES", "unknown"])
    mapped = source.str.lower().map({"yes": 1, "no": 0})
    assert mapped.iloc[:3].tolist() == [1, 0, 1]
    assert pd.isna(mapped.iloc[3])


def test_monthly_charge_exposure_only_for_churned_accounts():
    df = pd.DataFrame({"churn": [1, 0, 1], "monthly_charges": [50, 80, 25]})
    exposure = df.monthly_charges.where(df.churn.eq(1), 0)
    assert exposure.tolist() == [50, 0, 25]
    assert exposure.sum() == 75
