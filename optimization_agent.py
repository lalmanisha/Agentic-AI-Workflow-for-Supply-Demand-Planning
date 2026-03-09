from __future__ import annotations
import pandas as pd

class AllocationOptimizationAgent:
    """
    Heuristic allocation engine with segment priority:
    1. Hyperscaler
    2. Enterprise
    3. Channel
    """
    SEGMENT_PRIORITY = {"Hyperscaler": 1, "Enterprise": 2, "Channel": 3}

    def run(self, supply_df: pd.DataFrame) -> pd.DataFrame:
        df = supply_df.copy()
        df["segment_priority"] = df["segment"].map(self.SEGMENT_PRIORITY).fillna(99)
        df = df.sort_values(
            ["product_family", "sku", "region", "segment_priority", "forecast_mean"],
            ascending=[True, True, True, True, False],
        ).reset_index(drop=True)

        allocations = []
        for (pf, sku, region), group in df.groupby(["product_family", "sku", "region"], sort=False):
            remaining = float(group["available_supply"].sum())
            for _, row in group.iterrows():
                requested = float(row["forecast_mean"])
                allocated = min(requested, max(remaining, 0))
                remaining -= allocated
                service_level = 0 if requested == 0 else allocated / requested
                allocations.append({
                    **row.to_dict(),
                    "recommended_allocation": round(allocated, 1),
                    "remaining_pool_after_allocation": round(max(remaining, 0), 1),
                    "service_level": round(service_level, 3),
                })
        return pd.DataFrame(allocations)
