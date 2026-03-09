from __future__ import annotations
import pandas as pd
import numpy as np

class SupplyConstraintAgent:
    """Assess available supply and identify risk levels."""
    def run(self, forecast_df: pd.DataFrame) -> pd.DataFrame:
        df = forecast_df.copy()
        df["available_supply"] = df["supply_capacity"] + (0.35 * df["inventory_on_hand"])
        df["supply_gap"] = df["forecast_mean"] - df["available_supply"]
        df["risk_level"] = np.select(
            [df["supply_gap"] > 80, df["supply_gap"] > 20],
            ["High", "Medium"],
            default="Low",
        )
        return df
