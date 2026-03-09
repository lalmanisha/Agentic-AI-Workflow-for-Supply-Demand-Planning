from __future__ import annotations
import pandas as pd

class SignalAggregationAgent:
    """Merge CRM and ERP signals into a unified planning table."""
    def run(self, crm_df: pd.DataFrame, sap_df: pd.DataFrame) -> pd.DataFrame:
        merged = crm_df.merge(
            sap_df,
            on=["month", "product_family", "sku", "region", "segment"],
            how="inner",
        )
        merged["signal_score"] = (
            0.45 * merged["crm_pipeline"]
            + 0.35 * merged["crm_bookings"]
            + 0.20 * merged["crm_backlog"]
        )
        merged["constraint_score"] = (
            0.6 * merged["wafer_constraint_flag"] + 0.4 * merged["optics_constraint_flag"]
        )
        return merged.sort_values(
            ["month", "product_family", "sku", "region", "segment"]
        ).reset_index(drop=True)
