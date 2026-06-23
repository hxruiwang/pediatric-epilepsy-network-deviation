import argparse
from pathlib import Path

from epinetdev.pipeline import run_pipeline
from utils.reporting import save_metrics


def main() -> None:
    parser = argparse.ArgumentParser(description="Run multimodal epilepsy network-deviation analysis.")
    parser.add_argument("--config", default="config/default.yaml", help="Path to YAML config file.")
    args = parser.parse_args()

    results = run_pipeline(args.config)
    output_dir = Path("results")
    output_dir.mkdir(parents=True, exist_ok=True)
    save_metrics(results["outcomes"], output_dir / "outcome_metrics.csv")
    print("Analysis complete. Results written to results/.")


if __name__ == "__main__":
    main()
