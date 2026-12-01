
import pandas as pd


def clean_metrics(metrics):

    df = metrics.copy()

    # Remove records without a valid timestamp or server ID
    df = df.dropna(subset=["timestamp", "server_id"])

    # Remove duplicate measurements
    df = df.drop_duplicates(
        subset=["timestamp", "server_id"]
    )

    # Remove invalid CPU or memory values
    df = df[
        df["cpu_pct"].between(0, 100)
        & df["memory_pct"].between(0, 100)
    ]

    return df


def validate_servers(servers):

    df = servers.copy()

    # Server IDs must be unique
    if df["server_id"].duplicated().any():
        raise ValueError("Duplicate server IDs detected.")

    # Monthly costs must be positive
    if (df["monthly_cost_usd"] < 0).any():
        raise ValueError("Negative server costs detected.")

    return df


if __name__ == "__main__":

    from data_loader import load_servers, load_metrics

    servers = validate_servers(load_servers())
    metrics = clean_metrics(load_metrics())

    print("Servers validated:", len(servers))
    print("Clean metrics:", len(metrics))

