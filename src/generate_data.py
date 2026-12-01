
import pandas as pd
import numpy as np
from pathlib import Path

# Reproducibility: the same data is generated each time
np.random.seed(42)

# Project root is the parent of the src folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

servers_path = PROJECT_ROOT / "data" / "raw" / "servers.csv"
metrics_path = PROJECT_ROOT / "data" / "raw" / "metrics.csv"

servers = pd.read_csv(servers_path)

# Generate measurements every 3 hours for 30 days
timestamps = pd.date_range(
    start="2026-10-01",
    periods=30 * 8,
    freq="3h"
)

records = []

for _, server in servers.iterrows():

    server_id = server["server_id"]
    environment = server["environment"]
    criticality = server["criticality"]

    # Assign different workload patterns
    if server_id in ["SRV002", "SRV005", "SRV008"]:
        cpu_base = 4
        memory_base = 15

    elif server_id in ["SRV003", "SRV006", "SRV009"]:
        cpu_base = 8
        memory_base = 25

    elif server_id in ["SRV001", "SRV004", "SRV007"]:
        cpu_base = 45
        memory_base = 60

    else:
        cpu_base = 25
        memory_base = 40

    for timestamp in timestamps:

        # Simulate normal variation
        cpu = np.random.normal(cpu_base, 8)
        memory = np.random.normal(memory_base, 6)

        # Introduce some daily workload patterns
        hour = timestamp.hour

        if 9 <= hour <= 17:
            cpu += 10

        if environment == "Production":
            cpu += 5

        # Keep percentages within valid limits
        cpu = np.clip(cpu, 0, 100)
        memory = np.clip(memory, 0, 100)

        records.append({
            "timestamp": timestamp,
            "server_id": server_id,
            "cpu_pct": round(cpu, 2),
            "memory_pct": round(memory, 2)
        })

metrics = pd.DataFrame(records)

metrics.to_csv(metrics_path, index=False)

print("Metrics dataset generated successfully!")
print(f"Total observations: {len(metrics)}")
print(f"File saved at: {metrics_path}")
