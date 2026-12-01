
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

from src.data_loader import load_servers, load_metrics
from src.data_cleaning import clean_metrics, validate_servers
from src.analysis import analyze_servers
from src.optimizer import generate_recommendations


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Smart Cloud Spend Optimizer",
    page_icon="☁️",
    layout="wide"
)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def get_data():

    servers = validate_servers(load_servers())
    metrics = clean_metrics(load_metrics())

    analysis = analyze_servers(servers, metrics)

    recommendations = generate_recommendations(analysis)

    return servers, metrics, analysis, recommendations


servers, metrics, analysis, recommendations = get_data()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("☁️ Cloud Spend Optimizer")

environment_options = ["All"] + sorted(
    servers["environment"].unique().tolist()
)

selected_environment = st.sidebar.selectbox(
    "Environment",
    environment_options
)

# Filter servers
if selected_environment != "All":

    filtered_servers = servers[
        servers["environment"] == selected_environment
    ]

else:

    filtered_servers = servers.copy()


filtered_ids = filtered_servers["server_id"].tolist()

filtered_analysis = analysis[
    analysis["server_id"].isin(filtered_ids)
]

filtered_recommendations = recommendations[
    recommendations["server_id"].isin(filtered_ids)
]


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("Smart Cloud Spend Optimizer")

st.write(
    "Analyze cloud infrastructure usage, identify potential "
    "inefficiencies and estimate cost optimization opportunities."
)

st.caption(
    "Demo version — simulated infrastructure data and "
    "illustrative optimization assumptions."
)


# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_cost = filtered_servers["monthly_cost_usd"].sum()

total_servers = len(filtered_servers)

idle_candidates = filtered_recommendations[
    filtered_recommendations["recommendation"]
    == "Investigate shutdown"
]

candidate_count = len(idle_candidates)

potential_savings = (
    filtered_recommendations["potential_monthly_savings"]
    .sum()
)

savings_percentage = (
    potential_savings / total_cost * 100
    if total_cost > 0
    else 0
)


# --------------------------------------------------
# KPI DISPLAY
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Monthly Infrastructure Cost",
    f"${total_cost:,.2f}"
)

col2.metric(
    "Servers Monitored",
    total_servers
)

col3.metric(
    "Idle Candidates",
    candidate_count
)

col4.metric(
    "Potential Monthly Savings",
    f"${potential_savings:,.2f}",
    f"{savings_percentage:.1f}% of spend"
)


# --------------------------------------------------
# COST BY ENVIRONMENT
# --------------------------------------------------

st.subheader("Cloud Spending by Environment")

cost_by_environment = (
    filtered_servers.groupby("environment")[
        "monthly_cost_usd"
    ]
    .sum()
    .reset_index()
)

fig_cost = px.bar(
    cost_by_environment,
    x="environment",
    y="monthly_cost_usd",
    color="environment",
    title="Monthly Cost by Environment",
    labels={
        "environment": "Environment",
        "monthly_cost_usd": "Monthly Cost (USD)"
    }
)

st.plotly_chart(fig_cost, use_container_width=True)


# --------------------------------------------------
# CPU AND MEMORY ANALYSIS
# --------------------------------------------------

st.subheader("Server Resource Utilization")

fig_usage = px.scatter(
    filtered_analysis,
    x="avg_cpu",
    y="avg_memory",
    size="monthly_cost_usd",
    color="environment",
    hover_name="server_id",
    title="Average CPU vs Memory Utilization",
    labels={
        "avg_cpu": "Average CPU (%)",
        "avg_memory": "Average Memory (%)"
    }
)

st.plotly_chart(fig_usage, use_container_width=True)


# --------------------------------------------------
# RECOMMENDATIONS
# --------------------------------------------------

st.subheader("Optimization Recommendations")

st.caption(
    "These are investigation opportunities, not approved "
    "infrastructure changes."
)

st.dataframe(
    filtered_recommendations[
        [
            "server_id",
            "environment",
            "recommendation",
            "risk",
            "monthly_cost_usd",
            "potential_monthly_savings",
            "reason"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# SAVINGS SUMMARY
# --------------------------------------------------

st.subheader("Potential Savings by Recommendation")

savings_by_action = (
    filtered_recommendations.groupby("recommendation")[
        "potential_monthly_savings"
    ]
    .sum()
    .reset_index()
)

fig_savings = px.bar(
    savings_by_action,
    x="recommendation",
    y="potential_monthly_savings",
    color="recommendation",
    title="Monthly Savings Opportunities",
    labels={
        "recommendation": "Action",
        "potential_monthly_savings": "Potential Savings (USD)"
    }
)

st.plotly_chart(fig_savings, use_container_width=True)


# --------------------------------------------------
# DOWNLOAD REPORT
# --------------------------------------------------

st.subheader("Export Analysis")

csv_data = filtered_recommendations.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Recommendations CSV",
    data=csv_data,
    file_name="cloud_optimization_recommendations.csv",
    mime="text/csv"
)
