import pandas as pd
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.metrics import silhouette_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def _subtype_features(data: pd.DataFrame, config: dict) -> pd.DataFrame:
    prefixes = tuple(config["modalities"].values())
    cols = [c for c in data.columns if c.startswith(prefixes)]
    if not cols:
        raise ValueError("No network feature columns found for subtyping.")
    return data[cols]


def select_cluster_number(data: pd.DataFrame, config: dict) -> pd.DataFrame:
    x = _subtype_features(data, config)
    preprocessor = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    x_scaled = preprocessor.fit_transform(x)

    rows = []
    for k in range(config["subtyping"]["k_min"], config["subtyping"]["k_max"] + 1):
        labels = KMeans(
            n_clusters=k,
            random_state=config["project"].get("random_state", 42),
            n_init="auto",
        ).fit_predict(x_scaled)
        rows.append({"k": k, "silhouette": silhouette_score(x_scaled, labels)})
    return pd.DataFrame(rows)


def discover_subtypes(data: pd.DataFrame, config: dict) -> dict:
    x = _subtype_features(data, config)
    k = config["subtyping"].get("selected_k", 3)
    pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            (
                "cluster",
                KMeans(
                    n_clusters=k,
                    random_state=config["project"].get("random_state", 42),
                    n_init="auto",
                ),
            ),
        ]
    )
    labels = pipeline.fit_predict(x)
    return {"labels": labels + 1, "model": pipeline, "features": list(x.columns)}
