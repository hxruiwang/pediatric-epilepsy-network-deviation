import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def _feature_columns(data: pd.DataFrame, config: dict) -> list[str]:
    prefixes = tuple(config["modalities"].values())
    clinical_candidates = [
        "age",
        "sex",
        "seizure_frequency",
        "eeg_severity",
        "mri_negative",
        "baseline_fsiq",
    ]
    modality_cols = [c for c in data.columns if c.startswith(prefixes)]
    clinical_cols = [c for c in clinical_candidates if c in data.columns]
    return clinical_cols + modality_cols


def _build_classifier(config: dict) -> Pipeline:
    model_cfg = config["modeling"]
    clf = RandomForestClassifier(
        n_estimators=model_cfg.get("n_estimators", 500),
        max_depth=model_cfg.get("max_depth"),
        random_state=config["project"].get("random_state", 42),
        class_weight="balanced",
        n_jobs=-1,
    )
    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("classifier", clf),
        ]
    )


def evaluate_binary_model(y_true: pd.Series, y_prob: np.ndarray) -> dict[str, float]:
    return {
        "auc": roc_auc_score(y_true, y_prob),
        "auprc": average_precision_score(y_true, y_prob),
        "brier": brier_score_loss(y_true, y_prob),
    }


def train_single_outcome(data: pd.DataFrame, outcome_col: str, config: dict) -> dict:
    features = _feature_columns(data, config)
    valid = data[features + [outcome_col]].dropna(subset=[outcome_col])
    x = pd.get_dummies(valid[features], drop_first=True)
    y = valid[outcome_col].astype(int)

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=config["modeling"].get("test_size", 0.2),
        random_state=config["project"].get("random_state", 42),
        stratify=y,
    )

    model = _build_classifier(config)
    model.fit(x_train, y_train)
    y_prob = model.predict_proba(x_test)[:, 1]
    metrics = evaluate_binary_model(y_test, y_prob)

    return {
        "outcome": outcome_col,
        "features": list(x.columns),
        "metrics": metrics,
        "model": model,
    }


def cross_validate_outcome(data: pd.DataFrame, outcome_col: str, config: dict) -> pd.DataFrame:
    features = _feature_columns(data, config)
    valid = data[features + [outcome_col]].dropna(subset=[outcome_col])
    x = pd.get_dummies(valid[features], drop_first=True)
    y = valid[outcome_col].astype(int)

    cv = StratifiedKFold(
        n_splits=config["modeling"].get("n_splits", 5),
        shuffle=True,
        random_state=config["project"].get("random_state", 42),
    )
    rows = []
    for fold, (train_idx, test_idx) in enumerate(cv.split(x, y), start=1):
        model = _build_classifier(config)
        model.fit(x.iloc[train_idx], y.iloc[train_idx])
        y_prob = model.predict_proba(x.iloc[test_idx])[:, 1]
        row = {"fold": fold, "outcome": outcome_col}
        row.update(evaluate_binary_model(y.iloc[test_idx], y_prob))
        rows.append(row)

    return pd.DataFrame(rows)


def train_outcome_models(data: pd.DataFrame, config: dict) -> dict:
    results = {}
    for label, outcome_col in config["outcomes"].items():
        if outcome_col in data.columns and label != "longitudinal_fsiq_change":
            results[label] = train_single_outcome(data, outcome_col, config)
    return results
