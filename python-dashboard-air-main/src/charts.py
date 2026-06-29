import streamlit as st
import plotly.graph_objects as go

from src.constants import MODEL_COLORS, METRIC_COLUMNS
from src.transforms import build_chart_dataframe, build_metrics_bar_dataframe


def line_colors_for_columns(columns):
    """
    Return an ordered list of hex color strings matching display column names.

    Expects column names like 'Actual', 'ARIMA', 'LSTM', 'GRU'.
    """
    label_to_color = {
        "Actual": MODEL_COLORS["actual"],
        "ARIMA": MODEL_COLORS["pred_arima"],
        "LSTM": MODEL_COLORS["pred_lstm"],
        "GRU": MODEL_COLORS["pred_gru"],
    }
    return [label_to_color.get(col, "#ffffff") for col in columns]


def render_timeseries_chart(
    predictions,
    selected_model_cols,
    height=400,
):
    """
    Render a layered line chart of actual water level and model predictions.

    Uses Plotly for hover tooltips that show all values at the hovered time.
    """
    chart_df = build_chart_dataframe(predictions, selected_model_cols)

    value_cols = [c for c in chart_df.columns]
    colors = line_colors_for_columns(value_cols)

    fig = go.Figure()
    for i, col in enumerate(value_cols):
        fig.add_trace(
            go.Scatter(
                x=chart_df.index,
                y=chart_df[col],
                name=col,
                mode="lines",
                line=dict(color=colors[i]),
            )
        )

    fig.update_layout(
        hovermode="x unified",
        xaxis_title="Time",
        yaxis_title="Level (m)",
        height=height,
    )

    st.plotly_chart(fig, width="stretch")


def render_metrics_bar_chart(
    metrics,
    selected_models,
    selected_metric_cols=None,
    height=400,
):
    """
    Render a grouped bar chart showing selected metrics side by side per model.

    When selected_metric_cols is None, all five metrics are shown. Passing a
    filtered list restricts which metric groups appear on the x-axis.
    """
    chart_df = build_metrics_bar_dataframe(
        metrics,
        selected_models,
        selected_metric_cols if selected_metric_cols is not None else METRIC_COLUMNS,
    )

    if chart_df.empty:
        st.info("No models selected.")
        return

    st.bar_chart(
        chart_df,
        x_label="Metric",
        y_label="Value",
        color=[
            MODEL_COLORS.get("pred_%s" % model.lower(), "#94a3b8")
            for model in chart_df.columns
        ],
        stack=False,
        width="stretch",
        height=height,
    )


def render_metrics_line_chart(
    metrics,
    selected_models,
    selected_metric_cols=None,
):
    """
    Render a grouped bar chart showing selected metrics side by side per model.

    When selected_metric_cols is None, all five metrics are shown. Passing a
    filtered list restricts which metric groups appear on the x-axis.
    """
    chart_df = build_metrics_bar_dataframe(
        metrics,
        selected_models,
        selected_metric_cols if selected_metric_cols is not None else METRIC_COLUMNS,
    )

    if chart_df.empty:
        st.info("No models selected.")
        return

    st.line_chart(
        chart_df,
        x_label="Metric",
        y_label="Value",
        color=[
            MODEL_COLORS.get("pred_%s" % model.lower(), "#94a3b8")
            for model in chart_df.columns
        ],
        width="stretch",
    )


def render_single_metric_bar(metrics, metric_col, selected_models):
    """
    Render a bar chart for one metric across all selected models.

    The dataframe is transposed so that models become columns, which is
    required for st.bar_chart to accept one color per model.
    """

    df = (
        metrics.loc[
            [metric for metric in selected_models if metric in metrics.index],
            [metric_col],
        ]
        .copy()
        .T
    )

    df.index = [metric_col.upper()]

    st.bar_chart(
        df,
        color=[MODEL_COLORS.get("pred_%s" % m.lower(), "#94a3b8") for m in df.columns],
        stack=False,
        height=300,
        width="stretch",
    )
