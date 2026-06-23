import argparse
from pathlib import Path

import pandas as pd

from dataset import load_study_tables
from utils.config import load_config
from utils.statistics import compare_groups, correlate_with_outcome


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze early network remodeling and 12-month outcomes.")
    parser.add_argument("--config", default="config/default.yaml")
    args = parser.parse_args()

    config = load_config(args.config)
    tables = load_study_tables(config)
    if tables["longitudinal"] is None:
        raise FileNotFoundError("Longitudinal table is required for this analysis.")

    subject_id = config["data"]["subject_id_col"]
    data = tables["longitudinal"].merge(tables["outcomes"], on=subject_id)
    seizure_outcome = config["outcomes"]["seizure_freedom"]
    rows = []
    for col in [
        "delta_fc_deviation",
        "delta_multimodal_deviation",
        "delta_average_controllability",
        "delta_abnormal_state_occupancy",
    ]:
        if col in data.columns:
            row = {"feature": col}
            row.update(compare_groups(data, col, seizure_outcome))
            rows.append(row)

    if "delta_fc_deviation" in data.columns and config["outcomes"]["longitudinal_fsiq_change"] in data.columns:
        corr = correlate_with_outcome(
            data,
            "delta_fc_deviation",
            config["outcomes"]["longitudinal_fsiq_change"],
        )
        rows.append({"feature": "delta_fc_deviation_vs_delta_fsiq", **corr})

    output_dir = Path(config["project"]["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(output_dir / "longitudinal_results.csv", index=False)
    print("Saved longitudinal results.")


if __name__ == "__main__":
    main()
