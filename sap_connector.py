from __future__ import annotations
from pathlib import Path
import pandas as pd

class SAPConnector:
    """Mock SAP connector for demo purposes."""
    def __init__(self, data_path: str | Path):
        self.data_path = Path(data_path)

    def fetch_supply_signals(self) -> pd.DataFrame:
        df = pd.read_csv(self.data_path, parse_dates=["month"])
        supply = (
            df.groupby(["month", "product_family", "sku", "region", "segment"], as_index=False)[
                ["supply_capacity", "inventory_on_hand", "wafer_constraint_flag", "optics_constraint_flag"]
            ]
            .sum()
        )
        return supply
