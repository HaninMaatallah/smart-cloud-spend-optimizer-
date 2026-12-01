
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

SERVERS_PATH = PROJECT_ROOT / "data" / "raw" / "servers.csv"
METRICS_PATH = PROJECT_ROOT / "data" / "raw" / "metrics.csv"


def load_servers():
    """Load server inventory data."""
    return pd.read_csv(SERVERS_PATH)


def load_metrics():
    """Load monitoring metrics and parse timestamps."""
    df = pd.read_csv(METRICS_PATH)

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    return df


if __name__ == "__main__":
    servers = load_servers()
    metrics = load_metrics()

    print("Servers:")
    print(servers.head())

    print("\nMetrics:")
    print(metrics.head())

    print("\nNumber of servers:", len(servers))
    print("\nNumber of metric records:", len(metrics))
