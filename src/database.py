

import sqlite3
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DB_PATH = PROJECT_ROOT / "data" / "cloud_optimizer.db"
SCHEMA_PATH = PROJECT_ROOT / "sql" / "schema.sql"


def get_connection():

    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def create_database():

    with get_connection() as connection:

        schema = SCHEMA_PATH.read_text(encoding="utf-8")
        connection.executescript(schema)

    print("Database created successfully.")


def save_servers(servers):

    with get_connection() as connection:

        connection.execute("DELETE FROM servers")

        servers.to_sql(
            "servers",
            connection,
            if_exists="append",
            index=False
        )

    print("Servers saved.")


def save_metrics(metrics):

    with get_connection() as connection:

        connection.execute("DELETE FROM metrics")

        metrics.to_sql(
            "metrics",
            connection,
            if_exists="append",
            index=False
        )

    print("Metrics saved.")


def save_recommendations(recommendations):

    columns = [
        "server_id",
        "recommendation",
        "reason",
        "risk",
        "potential_monthly_savings",
        "potential_annual_savings"
    ]

    result = recommendations[columns].copy()

    result["status"] = "Pending review"

    with get_connection() as connection:

        connection.execute("DELETE FROM recommendations")

        result.to_sql(
            "recommendations",
            connection,
            if_exists="append",
            index=False
        )

    print("Recommendations saved.")


def query_database(sql):

    with get_connection() as connection:

        return pd.read_sql_query(sql, connection)
