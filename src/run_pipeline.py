
from src.data_loader import load_servers, load_metrics
from src.data_cleaning import clean_metrics, validate_servers
from src.analysis import analyze_servers
from src.optimizer import generate_recommendations
from src.database import (
    create_database,
    save_servers,
    save_metrics,
    save_recommendations
)


def run_pipeline():

    print("Starting cloud spend analysis...")

    # 1. Load
    servers = load_servers()
    metrics = load_metrics()

    print("Data loaded.")

    # 2. Validate and clean
    servers = validate_servers(servers)
    metrics = clean_metrics(metrics)

    print("Data cleaned.")

    # 3. Analyze
    analysis = analyze_servers(servers, metrics)

    print("Server analysis completed.")

    # 4. Generate recommendations
    recommendations = generate_recommendations(analysis)

    print("Recommendations generated.")

    # 5. Create database
    create_database()

    # 6. Save results
    save_servers(servers)
    save_metrics(metrics)
    save_recommendations(recommendations)

    print("Pipeline finished successfully!")

    return analysis, recommendations


if __name__ == "__main__":

    analysis, recommendations = run_pipeline()

    print("\nOptimization results:")
    print(
        recommendations[
            [
                "server_id",
                "recommendation",
                "risk",
                "potential_monthly_savings"
            ]
        ].to_string(index=False)
    )
