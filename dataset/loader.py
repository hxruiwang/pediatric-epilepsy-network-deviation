from pathlib import Path

import pandas as pd


def _read_csv(path: str | Path, required: bool = True) -> pd.DataFrame | None:
    path = Path(path)
    if not path.exists():
        if required:
            raise FileNotFoundError(f"Required data file not found: {path}")
        return None
    return pd.read_csv(path)


def load_study_tables(config: dict) -> dict[str, pd.DataFrame | None]:
    """Load de-identified study tables defined in the YAML config."""
    data_cfg = config["data"]
    return {
        "clinical": _read_csv(data_cfg["clinical_table"]),
        "outcomes": _read_csv(data_cfg["outcome_table"]),
        "network_features": _read_csv(data_cfg["network_feature_table"]),
        "longitudinal": _read_csv(data_cfg["longitudinal_feature_table"], required=False),
    }
