from datetime import date
import pandas as pd
import pytest
from analysis import analyze

BASE = pd.DataFrame([{"application":"A", "department":"IT", "assigned_seats":10, "active_users_30d":4, "annual_cost_per_seat":100, "renewal_date":"2026-06-01"}])
def test_estimates_and_review_recommendation():
    out = analyze(BASE, as_of=date(2026, 1, 1), window_days=90, active_threshold=.5)
    assert out.loc[0, "potential_reclaim_seats"] == 6
    assert out.loc[0, "potential_annual_savings"] == 600
    assert bool(out.loc[0, "review_recommended"])
    assert "Low 30-day utilization" in out.loc[0, "recommendation_reason"]
def test_renewal_window_inclusive():
    frame = BASE.copy(); frame["active_users_30d"] = 10; frame["renewal_date"] = "2026-04-01"
    out = analyze(frame, as_of=date(2026, 1, 1), window_days=90)
    assert bool(out.loc[0, "renewal_within_window"])
def test_rejects_invalid_active_count():
    frame = BASE.copy(); frame["active_users_30d"] = 11
    with pytest.raises(ValueError, match="cannot exceed"):
        analyze(frame)
def test_rejects_missing_fields():
    with pytest.raises(ValueError, match="Missing required columns"):
        analyze(pd.DataFrame({"application": ["A"]}))
