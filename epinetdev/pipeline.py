from pathlib import Path

import pandas as pd

from dataset import load_study_tables
from models.predictors import train_outcome_models
from models.subtyping import discover_subtypes
from utils.config import load_config


def merge_baseline_tables(tables: dict, subject_id_col: str) -> pd.DataFrame:
    merged = tables["clinical"].merge(tables["network_features"], on=subject_id_col)
    merged = merged.merge(tables["outcomes"], on=subject_id_col)
    return merged


def run_pipeline(config_path: str | Path) -> dict:
    config = load_config(config_path)
    tables = load_study_tables(config)
    subject_id_col = config["data"]["subject_id_col"]
    data = merge_baseline_tables(tables, subject_id_col)

    outcome_results = train_outcome_models(data, config)
    subtype_results = discover_subtypes(data, config)

    output_dir = Path(config["project"]["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(subtype_results["labels"], columns=["network_subtype"]).to_csv(
        output_dir / "subtype_labels.csv", index=False
    )

    return {"outcomes": outcome_results, "subtypes": subtype_results}
