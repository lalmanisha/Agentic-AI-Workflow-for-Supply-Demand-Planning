from __future__ import annotations
import pandas as pd

class ScenarioSimulationAgent:
    """Apply simple planning scenarios to forecast outputs."""
    def run(
        self,
        allocation_df: pd.DataFrame,
        hyperscaler_demand_shock: float = 0.20,
        optics_supply_drop: float = 0.15,
    ) -> pd.DataFrame:
        df = allocation_df.copy()

        demand_mask = df["segment"].eq("Hyperscaler")
        df.loc[demand_mask, "scenario_forecast_mean"] = (
            df.loc[demand_mask, "forecast_mean"] * (1 + hyperscaler_demand_shock)
        )
        df.loc[~demand_mask, "scenario_forecast_mean"] = df.loc[~demand_mask, "forecast_mean"]

        supply_mask = df["product_family"].eq("Optics Modules")
        df.loc[supply_mask, "scenario_available_supply"] = (
            df.loc[supply_mask, "available_supply"] * (1 - optics_supply_drop)
        )
        df.loc[~supply_mask, "scenario_available_supply"] = df.loc[~supply_mask, "available_supply"]

        df["scenario_gap"] = df["scenario_forecast_mean"] - df["scenario_available_supply"]
        return df
