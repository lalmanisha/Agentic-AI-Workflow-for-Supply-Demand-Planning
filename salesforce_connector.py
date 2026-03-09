from __future__ import annotations
from pathlib import Path
import pandas as pd

class SalesforceConnector:
    """Mock Salesforce connector for demo purposes."""
    def __init__(self, data_path: str | Path):
        self.data_path = Path(data_path)

    def fetch_demand_signals(self) -> pd.DataFrame:
        df = pd.read_csv(self.data_path, parse_dates=["month"])
        demand = (
            df.groupby(["month", "product_family", "sku", "region", "segment"], as_index=False)[
                ["bookings", "pipeline", "backlog"]
            ]
            .sum()
            .rename(columns={
                "bookings": "crm_bookings",
                "pipeline": "crm_pipeline",
                "backlog": "crm_backlog",
            })
        )
        return demand
