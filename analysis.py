"""Analysis functions for swimmer performance and prediction."""

import pandas as pd
from sklearn.linear_model import LinearRegression
from typing import Dict, List, Optional


def build_performance_dataframe(results: List[Dict]) -> pd.DataFrame:
    df = pd.DataFrame(results)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")
    return df


def predict_improvement(df: pd.DataFrame) -> Optional[Dict]:
    if df.empty or len(df) < 3:
        return None

    events = df["event"].unique()
    event = events[0]
    subset = df[df["event"] == event].copy()
    if len(subset) < 3:
        return None

    subset = subset.sort_values("date")
    subset["days_since_start"] = (subset["date"] - subset["date"].min()).dt.days

    X = subset[["days_since_start"]].to_numpy()
    y = subset["time_seconds"].to_numpy()

    model = LinearRegression()
    model.fit(X, y)

    slope = float(model.coef_[0])
    intercept = float(model.intercept_)
    prediction_30 = float(model.predict([[30]])[0])

    return {
        "event": event,
        "trend_per_day": slope,
        "current_best_seconds": float(subset["time_seconds"].min()),
        "predicted_30_days": prediction_30,
        "model_intercept": intercept,
    }


def rate_swim(time_seconds: float, personal_best: float) -> str:
    if personal_best <= 0:
        return "unknown"
    ratio = time_seconds / personal_best
    if ratio <= 1.02:
        return "Excellent"
    if ratio <= 1.10:
        return "Good"
    if ratio <= 1.20:
        return "Average"
    return "Needs Improvement"


def summarize_trend(df: pd.DataFrame) -> Dict:
    if df.empty:
        return {
            "count": 0,
            "best_time": None,
            "average_time": None,
            "worst_time": None,
        }

    return {
        "count": len(df),
        "best_time": float(df["time_seconds"].min()),
        "average_time": float(df["time_seconds"].mean()),
        "worst_time": float(df["time_seconds"].max()),
    }
