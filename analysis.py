from __future__ import annotations
from datetime import date, timedelta
from pathlib import Path
import pandas as pd

REQUIRED = {"application", "department", "assigned_seats", "active_users_30d", "annual_cost_per_seat", "renewal_date"}

def analyze(frame: pd.DataFrame, as_of: date | None = None, window_days: int = 90, active_threshold: float = 0.5) -> pd.DataFrame:
    """Deterministic review recommendations; never executes access changes.

    Potential savings = seats above observed 30-day active users * annual seat cost.
    Estimate excludes contract minimums, taxes, and unverified operational needs.
    """
    as_of = as_of or date.today()
    missing = REQUIRED - set(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    data = frame.copy()
    for column in ("assigned_seats", "active_users_30d", "annual_cost_per_seat"):
        data[column] = pd.to_numeric(data[column], errors="raise")
        if (data[column] < 0).any():
            raise ValueError(f"{column} must not contain negative values")
    if (data.active_users_30d > data.assigned_seats).any():
        raise ValueError("active_users_30d cannot exceed assigned_seats")
    if not 0 <= active_threshold <= 1:
        raise ValueError("active_threshold must be between 0 and 1")
    data["utilization"] = data.apply(lambda r: r.active_users_30d / r.assigned_seats if r.assigned_seats else 0.0, axis=1)
    data["potential_reclaim_seats"] = (data.assigned_seats - data.active_users_30d).astype(int)
    data["potential_annual_savings"] = data.potential_reclaim_seats * data.annual_cost_per_seat
    data["renewal_date"] = pd.to_datetime(data.renewal_date, errors="raise").dt.date
    horizon = as_of + timedelta(days=window_days)
    data["renewal_within_window"] = data.renewal_date.map(lambda d: as_of <= d <= horizon)
    data["review_recommended"] = (data.utilization < active_threshold) | data.renewal_within_window
    data["recommendation_reason"] = data.apply(lambda r: "; ".join(reason for condition, reason in [(r.utilization < active_threshold, f"Low 30-day utilization ({r.utilization:.0%})"), (r.renewal_within_window, f"Renewal within {window_days} days")] if condition) or "No rule triggered", axis=1)
    return data

def load_csv(path: str | Path) -> pd.DataFrame:
    return pd.read_csv(path)
