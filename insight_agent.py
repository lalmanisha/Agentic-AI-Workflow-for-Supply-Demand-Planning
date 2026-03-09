from __future__ import annotations
import pandas as pd

class ExecutiveInsightAgent:
    """Convert planning outputs into concise executive actions."""
    def run(self, scenario_df: pd.DataFrame):
        summary = (
            scenario_df.groupby(["product_family", "region"], as_index=False)[
                ["forecast_mean", "available_supply", "supply_gap", "scenario_gap"]
            ]
            .sum()
            .sort_values("scenario_gap", ascending=False)
        )

        actions = []
        for _, row in summary.head(6).iterrows():
            pf = row["product_family"]
            region = row["region"]
            gap = row["scenario_gap"]
            if gap > 150:
                actions.append(
                    f"{pf} / {region}: high risk scenario gap ({gap:.0f}). Review constrained supply and protect strategic allocations."
                )
            elif gap > 60:
                actions.append(
                    f"{pf} / {region}: moderate scenario gap ({gap:.0f}). Increase monitoring and evaluate rebalancing options."
                )
            else:
                actions.append(
                    f"{pf} / {region}: manageable scenario gap ({gap:.0f}). No immediate intervention required."
                )
        return summary, actions
