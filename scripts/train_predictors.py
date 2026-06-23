import argparse
from pathlib import Path

from dataset import load_study_tables
from epinetdev.pipeline import merge_baseline_tables
from models.predictors import cross_validate_outcome
from utils.config import load_config


def main() -> None:
    parser = argparse.ArgumentParser(description="Train and cross-validate outcome-prediction models.")
    parser.add_argument("--config", default="config/default.yaml")
    args = parser.parse_args()

    config = load_config(args.config)
    tables = load_study_tables(config)
    data = merge_baseline_tables(tables, config["data"]["subject_id_col"])

    output_dir = Path(config["project"]["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)
    for label, outcome_col in config["outcomes"].items():
        if label == "longitudinal_fsiq_change" or outcome_col not in data.columns:
            continue
        cv = cross_validate_outcome(data, outcome_col, config)
        cv.to_csv(output_dir / f"cv_{label}.csv", index=False)
        print(f"Saved cross-validation metrics for {label}.")


if __name__ == "__main__":
    main()
