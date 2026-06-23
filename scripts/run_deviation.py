import argparse
from pathlib import Path

import pandas as pd

from epinetdev.deviation import compute_multimodal_index
from utils.config import load_config


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize multimodal network-deviation burden.")
    parser.add_argument("--config", default="config/default.yaml")
    parser.add_argument("--input", default=None, help="Deviation-feature table. Defaults to network_feature_table.")
    parser.add_argument("--output", default="results/deviation_summary.csv")
    args = parser.parse_args()

    config = load_config(args.config)
    input_path = args.input or config["data"]["network_feature_table"]
    features = pd.read_csv(input_path)
    subject_id = config["data"]["subject_id_col"]
    feature_index = features[subject_id] if subject_id in features.columns else None
    x = features.drop(columns=[subject_id], errors="ignore")
    summary = compute_multimodal_index(x, config["modalities"])
    if feature_index is not None:
        summary.insert(0, subject_id, feature_index)

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(args.output, index=False)
    print(f"Saved deviation summary to {args.output}")


if __name__ == "__main__":
    main()
