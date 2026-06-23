from pathlib import Path

import pandas as pd


def save_metrics(metrics: dict, output_path: str | Path) -> None:
    rows = []
    for outcome, result in metrics.items():
        row = {"outcome": outcome}
        row.update(result["metrics"])
        rows.append(row)
    pd.DataFrame(rows).to_csv(output_path, index=False)
