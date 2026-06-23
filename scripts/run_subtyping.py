import argparse
from pathlib import Path

import pandas as pd

from dataset import load_study_tables
from epinetdev.pipeline import merge_baseline_tables
from models.subtyping import discover_subtypes, select_cluster_number
from utils.config import load_config


def main() -> None:
    parser = argparse.ArgumentParser(description="Run network subtype discovery.")
    parser.add_argument("--config", default="config/default.yaml")
    args = parser.parse_args()

    config = load_config(args.config)
    tables = load_study_tables(config)
    data = merge_baseline_tables(tables, config["data"]["subject_id_col"])
    output_dir = Path(config["project"]["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)

    k_table = select_cluster_number(data, config)
    subtype_results = discover_subtypes(data, config)
    labels = pd.DataFrame(
        {
            config["data"]["subject_id_col"]: data[config["data"]["subject_id_col"]],
            "network_subtype": subtype_results["labels"],
        }
    )
    k_table.to_csv(output_dir / "subtype_k_selection.csv", index=False)
    labels.to_csv(output_dir / "subtype_labels.csv", index=False)
    print("Saved subtype results.")


if __name__ == "__main__":
    main()
