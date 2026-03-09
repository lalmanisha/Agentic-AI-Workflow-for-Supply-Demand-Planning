from __future__ import annotations
from pathlib import Path
import pandas as pd

from integrations.salesforce_connector import SalesforceConnector
from integrations.sap_connector import SAPConnector
from agents.signal_agent import SignalAggregationAgent
from agents.forecast_agent import DemandForecastAgent
from agents.supply_agent import SupplyConstraintAgent
from agents.optimization_agent import AllocationOptimizationAgent
from agents.scenario_agent import ScenarioSimulationAgent
from agents.insight_agent import ExecutiveInsightAgent

class PlanningOrchestrator:
    """Runs the end-to-end agentic planning workflow."""
    def __init__(self, data_path: str | Path):
        self.data_path = Path(data_path)

    def run(self):
        crm = SalesforceConnector(self.data_path).fetch_demand_signals()
        sap = SAPConnector(self.data_path).fetch_supply_signals()

        signal_df = SignalAggregationAgent().run(crm, sap)
        forecast_df = DemandForecastAgent().run(signal_df)
        supply_df = SupplyConstraintAgent().run(forecast_df)
        allocation_df = AllocationOptimizationAgent().run(supply_df)
        scenario_df = ScenarioSimulationAgent().run(allocation_df)
        summary_df, actions = ExecutiveInsightAgent().run(scenario_df)

        return {
            "signal_df": signal_df,
            "forecast_df": forecast_df,
            "supply_df": supply_df,
            "allocation_df": allocation_df,
            "scenario_df": scenario_df,
            "summary_df": summary_df,
            "actions": actions,
        }

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    data_path = root / "data" / "synthetic_ai_infra_planning_data.csv"
    result = PlanningOrchestrator(data_path).run()

    print("\n=== Executive Actions ===")
    for action in result["actions"]:
        print("-", action)

    print("\n=== Top Summary Rows ===")
    print(result["summary_df"].head(10).to_string(index=False))
