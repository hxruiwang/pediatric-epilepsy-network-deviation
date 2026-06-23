import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


def compute_deviation_scores(
    patient_features: pd.DataFrame,
    normative_features: pd.DataFrame,
    covariates: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Estimate feature-wise deviations from a normative reference cohort.

    If covariates are supplied, a linear normative model is fit in the
    reference cohort and patient residuals are standardized by reference
    residual variability. If covariates are absent, features are z-scored
    against the reference cohort.
    """
    common_features = patient_features.columns.intersection(normative_features.columns)
    if common_features.empty:
        raise ValueError("No shared feature columns between patient and normative data.")

    patient_x = patient_features[common_features].astype(float)
    norm_x = normative_features[common_features].astype(float)

    if covariates is None:
        mu = norm_x.mean(axis=0)
        sigma = norm_x.std(axis=0).replace(0, np.nan)
        return (patient_x - mu) / sigma

    norm_cov = covariates.loc[norm_x.index].astype(float)
    patient_cov = covariates.loc[patient_x.index].astype(float)
    deviations = pd.DataFrame(index=patient_x.index, columns=common_features, dtype=float)

    for feature in common_features:
        model = LinearRegression()
        model.fit(norm_cov, norm_x[feature])
        norm_residual = norm_x[feature] - model.predict(norm_cov)
        residual_sd = norm_residual.std()
        residual_sd = residual_sd if residual_sd > 0 else np.nan
        patient_residual = patient_x[feature] - model.predict(patient_cov)
        deviations[feature] = patient_residual / residual_sd

    return deviations


def compute_multimodal_index(deviation_table: pd.DataFrame, modality_prefixes: dict[str, str]) -> pd.DataFrame:
    """Summarize absolute deviation burden by modality and overall composite."""
    out = pd.DataFrame(index=deviation_table.index)
    modality_cols = []
    for modality, prefix in modality_prefixes.items():
        cols = [c for c in deviation_table.columns if c.startswith(prefix)]
        if cols:
            name = f"{modality}_deviation"
            out[name] = deviation_table[cols].abs().mean(axis=1)
            modality_cols.append(name)

    if not modality_cols:
        raise ValueError("No modality columns matched the configured prefixes.")

    out["multimodal_deviation"] = out[modality_cols].mean(axis=1)
    return out
