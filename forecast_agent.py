from __future__ import annotations
import pandas as pd

class DemandForecastAgent:
    """
    Simple forecasting agent using:
    - trailing 3-month rolling average
    - pipeline-driven lift
    - constraint-aware confidence band
    """
    def run(self, signal_df: pd.DataFrame, horizon_months: int = 1) -> pd.DataFrame:
        df = signal_df.copy()
        df = df.sort_values(["product_family", "sku", "region", "segment", "month"])
        group_cols = ["product_family", "sku", "region", "segment"]

        df["rolling_bookings"] = (
            df.groupby(group_cols)["crm_bookings"]
            .transform(lambda s: s.rolling(window=3, min_periods=1).mean())
        )
        df["pipeline_lift"] = (df["crm_pipeline"] - df["crm_bookings"]).clip(lower=0) * 0.15
        df["forecast_mean"] = df["rolling_bookings"] + df["pipeline_lift"]

        uncertainty = 0.12 + 0.08 * df["constraint_score"].clip(upper=1.0)
        df["forecast_low"] = (df["forecast_mean"] * (1 - uncertainty)).round(0)
        df["forecast_high"] = (df["forecast_mean"] * (1 + uncertainty)).round(0)

        latest_month = df["month"].max()
        result = df[df["month"] == latest_month].copy()
        result["forecast_month"] = latest_month + pd.offsets.MonthBegin(horizon_months)
        return result[
            [
                "forecast_month",
                "product_family",
                "sku",
                "region",
                "segment",
                "forecast_mean",
                "forecast_low",
                "forecast_high",
                "supply_capacity",
                "inventory_on_hand",
                "constraint_score",
            ]
        ].reset_index(drop=True)
