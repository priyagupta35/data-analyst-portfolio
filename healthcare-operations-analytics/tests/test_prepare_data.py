"""Lightweight tests for core appointment feature definitions."""
import pandas as pd


def test_lead_time_is_calendar_day_difference():
    scheduled = pd.to_datetime(["2016-05-01 08:00:00+00:00"])
    appointment = pd.to_datetime(["2016-05-04 09:00:00+00:00"])
    lead = (appointment.floor("D") - scheduled.floor("D")).days
    assert lead == 3


def test_no_show_mapping():
    source = pd.Series(["Yes", "No", "YES", "unknown"])
    mapped = source.str.lower().map({"yes": 1, "no": 0})
    assert mapped.iloc[:3].tolist() == [1, 0, 1]
    assert pd.isna(mapped.iloc[3])
