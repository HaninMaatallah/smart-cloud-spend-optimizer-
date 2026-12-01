# Smart Cloud Spend Optimizer

A Python-based FinOps analytics application designed to identify potential cloud infrastructure inefficiencies and estimate cost optimization opportunities.

## Business Problem

Organizations may spend money on cloud infrastructure that is underutilized, oversized, or unnecessarily running. This project analyzes server performance metrics and estimated infrastructure costs to identify optimization opportunities.

## Objectives

- Analyze CPU and memory utilization.
- Identify persistently underutilized servers.
- Detect potential capacity risks.
- Estimate monthly and annual cost savings.
- Generate explainable optimization recommendations.
- Provide an interactive management dashboard.

## Technologies

- Python
- pandas
- NumPy
- SQLite
- SQL
- Streamlit
- Plotly
- pytest
- Git & GitHub

## Project Architecture

Raw Data → Data Cleaning → Utilization Analysis → Optimization Engine → Database → Streamlit Dashboard

## Key Features

- Infrastructure cost analysis
- Server utilization analytics
- Idle server investigation
- Rightsizing opportunities
- Potential savings calculation
- Risk-aware recommendations
- Interactive dashboard
- CSV export

## Data

This project uses simulated cloud infrastructure data. Costs and optimization percentages are illustrative assumptions and do not represent actual provider billing or realized company savings.

## How to Run

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Generate sample metrics using `python -m src.generate_data`.
5. Run the pipeline using `python -m src.run_pipeline`.
6. Launch the dashboard using `streamlit run app/streamlit_app.py`.

## Limitations

- Simulated monitoring data
- Illustrative pricing assumptions
- Recommendations require human validation
- No real infrastructure changes are performed

## Future Improvements

- Integration with cloud billing exports
- AWS or Azure monitoring API integration
- More detailed instance pricing
- Workload seasonality analysis
- Forecasting
- Historical savings tracking
- Advanced recommendation scoring
