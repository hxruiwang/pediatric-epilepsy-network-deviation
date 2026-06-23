import pandas as pd
from scipy.stats import pearsonr, ttest_ind


def compare_groups(data: pd.DataFrame, value_col: str, group_col: str) -> dict:
    groups = [g[value_col].dropna() for _, g in data.groupby(group_col)]
    if len(groups) != 2:
        raise ValueError("compare_groups expects exactly two groups.")
    stat, p_value = ttest_ind(groups[0], groups[1], equal_var=False)
    return {"t": stat, "p": p_value}


def correlate_with_outcome(data: pd.DataFrame, x_col: str, y_col: str) -> dict:
    valid = data[[x_col, y_col]].dropna()
    r_value, p_value = pearsonr(valid[x_col], valid[y_col])
    return {"r": r_value, "p": p_value}
