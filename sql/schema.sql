
CREATE TABLE IF NOT EXISTS servers (
    server_id TEXT PRIMARY KEY,
    environment TEXT NOT NULL,
    instance_type TEXT NOT NULL,
    region TEXT NOT NULL,
    monthly_cost_usd REAL NOT NULL,
    criticality TEXT NOT NULL,
    owner TEXT
);

CREATE TABLE IF NOT EXISTS metrics (
    metric_id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    server_id TEXT NOT NULL,
    cpu_pct REAL NOT NULL,
    memory_pct REAL NOT NULL,
    FOREIGN KEY (server_id)
        REFERENCES servers(server_id)
);

CREATE TABLE IF NOT EXISTS recommendations (
    recommendation_id INTEGER PRIMARY KEY AUTOINCREMENT,
    server_id TEXT NOT NULL,
    recommendation TEXT NOT NULL,
    reason TEXT,
    risk TEXT,
    potential_monthly_savings REAL,
    potential_annual_savings REAL,
    status TEXT DEFAULT 'Pending review',
    FOREIGN KEY (server_id)
        REFERENCES servers(server_id)
);
