from __future__ import annotations
from pathlib import Path
import sys
import matplotlib.pyplot as plt
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from workflows.planning_orchestrator import PlanningOrchestrator

st.set_page_config(page_title="Agentic Supply-Demand Planning", layout="wide")
st.title("Agentic Supply-Demand Planning Dashboard")
st.caption("Synthetic demo integrating Salesforce-style demand signals and SAP-style supply signals.")

data_path = ROOT / "data" / "synthetic_ai_infra_planning_data.csv"
result = PlanningOrchestrator(data_path).run()

summary_df = result["summary_df"]
scenario_df = result["scenario_df"]
actions = result["actions"]

col1, col2, col3 = st.columns(3)
col1.metric("Rows in Scenario Plan", f"{len(scenario_df):,}")
col2.metric("Total Base Supply Gap", f"{scenario_df['supply_gap'].sum():,.0f}")
col3.metric("Total Scenario Gap", f"{scenario_df['scenario_gap'].sum():,.0f}")

st.subheader("Executive Actions")
for item in actions:
    st.write(f"- {item}")

st.subheader("Scenario Gap by Product Family and Region")
st.dataframe(summary_df, use_container_width=True)

chart_df = (
    summary_df.groupby("product_family", as_index=False)[["supply_gap", "scenario_gap"]]
    .sum()
    .sort_values("scenario_gap", ascending=False)
)

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(chart_df["product_family"], chart_df["supply_gap"], label="Base Gap")
ax.bar(chart_df["product_family"], chart_df["scenario_gap"], alpha=0.6, label="Scenario Gap")
ax.set_title("Base vs Scenario Gap by Product Family")
ax.set_ylabel("Units")
ax.tick_params(axis="x", rotation=20)
ax.legend()
plt.tight_layout()
st.pyplot(fig)

st.subheader("Detailed Scenario View")
st.dataframe(
    scenario_df[
        [
            "forecast_month",
            "product_family",
            "sku",
            "region",
            "segment",
            "forecast_mean",
            "available_supply",
            "recommended_allocation",
            "service_level",
            "scenario_gap",
            "risk_level",
        ]
    ].sort_values(["scenario_gap", "service_level"], ascending=[False, True]),
    use_container_width=True,
)
