
import pandas as pd

from src.optimizer import generate_recommendations


def make_analysis():

    return pd.DataFrame([
        {
            "server_id": "SRV001",
            "environment": "Development",
            "instance_type": "Medium",
            "criticality": "Low",
            "monthly_cost_usd": 100,
            "avg_cpu": 3,
            "avg_memory": 10,
            "max_cpu": 10,
            "max_memory": 20,
            "low_usage_ratio": 0.95,
            "monitoring_days": 30
        }
    ])


def test_idle_server_is_flagged():

    result = generate_recommendations(make_analysis())

    assert result.iloc[0]["recommendation"] == "Investigate shutdown"


def test_idle_server_savings():

    result = generate_recommendations(make_analysis())

    assert result.iloc[0]["potential_monthly_savings"] == 100


def test_annual_savings():

    result = generate_recommendations(make_analysis())

    assert result.iloc[0]["potential_annual_savings"] == 1200
