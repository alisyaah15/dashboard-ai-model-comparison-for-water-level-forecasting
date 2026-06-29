import pandas as pd
import streamlit as st

from src.constants import MODEL_LABELS, METRIC_COLUMNS


@st.cache_data
def build_chart_dataframe(predictions, selected_model_cols):
    """
    Merge actual water level data with selected prediction columns into one
    wide-format dataframe indexed by datetime, suitable for st.line_chart.
    """
    base = predictions[["datetime", "actual"]].copy().set_index("datetime").rename(
        columns={
            "actual": "Actual",
        }
    )

    for col in selected_model_cols:
        if col in predictions.columns:
            label = MODEL_LABELS[col]
            pred_df = predictions[["datetime", col]].copy().set_index("datetime").rename(columns={col: label})
            base = base.join(pred_df, how="left")
    return base


@st.cache_data
def build_metrics_bar_dataframe(metrics, selected_models, selected_metric_cols):
    """
    Produce a wide-format dataframe of metric values for st.bar_chart.

    Rows are metric names (uppercased); columns are selected model names.
    """
    rows = {}
    for model in selected_models:
        if model not in metrics.index:
            continue
        rows[model] = {
            m.upper(): metrics.loc[model, m]
            for m in selected_metric_cols
            if m in metrics.columns
        }
    return pd.DataFrame(rows)


@st.cache_data
def build_normalised_scores(metrics, selected_models):
    """
    Compute normalised performance scores (0 to 1, higher = better) for each model.

    For metrics where lower is better (MAE, RMSE, MAPE), the normalised value
    is inverted so that a higher bar always represents a better result.
    Returns a DataFrame indexed by model name.
    """
    lower_better = {"mae", "rmse", "mape"}
    rows = []
    for model in selected_models:
        if model not in metrics.index:
            continue
        row = {"Model": model}
        for m in METRIC_COLUMNS:
            col_min = metrics[m].min()
            col_max = metrics[m].max()
            span = col_max - col_min if col_max != col_min else 1
            norm = (metrics.loc[model, m] - col_min) / span
            row[m.upper()] = round(1 - norm if m in lower_better else norm, 4)
        rows.append(row)
    if not rows:
        return pd.DataFrame()
    return pd.DataFrame(rows).set_index("Model")


@st.cache_data
def compute_residual_stats(predictions):
    """
    Compute mean, max, min, and std of absolute residuals per model.

    Returns a DataFrame indexed by model display label.
    """
    rows = []
    for col, label in MODEL_LABELS.items():
        if col not in predictions.columns:
            continue
        residuals = (predictions["actual"] - predictions[col]).abs()
        rows.append(
            {
                "Model": label,
                "Mean": round(residuals.mean(), 6),
                "Max": round(residuals.max(), 6),
                "Min": round(residuals.min(), 6),
                "Std": round(residuals.std(), 6),
            }
        )
    return pd.DataFrame(rows).set_index("Model")


def best_model_by_rmse(metrics):
    """Return the model name string with the lowest RMSE."""
    return metrics["rmse"].idxmin()


def highlight_model_rows(row):
    """
    Pandas Styler row function that tints each row with its model color.

    Intended for use with DataFrame.style.apply(highlight_model_rows, axis=1).
    """
    from src.constants import MODEL_ROW_COLORS

    color = MODEL_ROW_COLORS.get(row.name, "")
    return ["background-color: %s" % color] * len(row)
