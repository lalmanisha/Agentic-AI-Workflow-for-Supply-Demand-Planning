# AI Agentic Supply-Demand Planning System

A portfolio-style package that demonstrates an **agentic workflow for supply-demand planning** with mock enterprise data integration inspired by Salesforce-style CRM signals and SAP-style ERP / supply signals.

## What this package includes

- **Synthetic planning data** for AI infrastructure products
- **Jupyter notebook** for exploration and scenario analysis
- **Modular agents** for signal aggregation, forecasting, supply analysis, optimization, simulation, and executive insights
- **Planning orchestrator** that runs the full workflow
- **Streamlit dashboard** for executive-style review
- **Architecture diagram**
- **Medium article draft**

## Project structure

```text
ai_supply_demand_agent/
├── README.md
├── requirements.txt
├── architecture/
│   ├── agentic_planning_architecture.png
│   └── workflow_overview.txt
├── data/
│   └── synthetic_ai_infra_planning_data.csv
├── notebooks/
│   └── agentic_planning_demo.ipynb
├── agents/
│   ├── signal_agent.py
│   ├── forecast_agent.py
│   ├── supply_agent.py
│   ├── optimization_agent.py
│   ├── scenario_agent.py
│   └── insight_agent.py
├── workflows/
│   └── planning_orchestrator.py
├── integrations/
│   ├── salesforce_connector.py
│   └── sap_connector.py
├── dashboards/
│   └── executive_dashboard.py
└── docs/
    └── medium_article.md
```

## Quick start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the orchestrator

```bash
python workflows/planning_orchestrator.py
```

### 3. Launch the dashboard

```bash
streamlit run dashboards/executive_dashboard.py
```

## Agent workflow

1. Salesforce-style demand signals are read from the synthetic data.
2. SAP-style supply signals are read from the synthetic data.
3. The Signal Aggregation Agent merges them into a planning table.
4. The Forecast Agent creates a simple hierarchical forecast.
5. The Supply Agent estimates available supply and risk.
6. The Optimization Agent recommends allocations.
7. The Scenario Agent applies a demand/supply shock.
8. The Insight Agent produces executive actions.

## Notes

- This project uses **synthetic data** for demonstration.
- The connectors are **mock connectors**, structured to show how enterprise system integration would fit into an agentic workflow.
- The forecasting and optimization logic are intentionally lightweight so the package remains easy to understand and extend.

## Extension ideas

- Replace the simple forecast logic with ML or time-series models
- Add account-level prioritization
- Add LangGraph or state-machine orchestration
- Connect to real APIs or warehouse tables
- Add cost and revenue optimization
