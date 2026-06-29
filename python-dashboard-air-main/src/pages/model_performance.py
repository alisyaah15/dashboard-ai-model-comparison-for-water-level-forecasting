import streamlit as st

from src.charts import (
    render_metrics_line_chart,
    render_single_metric_bar,
)
from src.components import model_checkboxes
from src.transforms import best_model_by_rmse, highlight_model_rows
from src.constants import METRIC_COLUMNS, MODEL_LABELS

# get data from session state
metrics = st.session_state.get("metrics")
predictions = st.session_state.get("predictions")

# get best model based on RMSE
best_model = best_model_by_rmse(metrics)

# define header
st.title("Model Performance")
st.caption("Perbandingan evaluasi metrik antar model prediksi")

# filter and export controls
filter_col, metric_col, export_col = st.columns(3)

with filter_col:
    st.caption("Model yang dibandingkan")
    selected_keys = model_checkboxes("perf")
    selected_models = [MODEL_LABELS[k] for k in selected_keys if k in MODEL_LABELS]

with metric_col:
    st.caption("Metrik yang ditampilkan")
    selected_metrics = st.multiselect(
        "Metrics",
        METRIC_COLUMNS,
        default=METRIC_COLUMNS,
        key="perf_metrics",
        label_visibility="collapsed",
        format_func=lambda x: x.upper(),
    )

with export_col:
    st.caption("Aksi")

    export_metrics, export_predictions = st.columns(2)
    export_metrics.download_button(
        label=":material/download: Download data metrik",
        data=metrics.to_csv().encode("utf-8"),
        file_name="metrics.csv",
        mime="text/csv",
        width="stretch",
    )

    export_predictions.download_button(
        label=":material/download: Download data prediksi",
        data=predictions.to_csv(index=False).encode("utf-8"),
        file_name="predictions.csv",
        mime="text/csv",
        width="stretch",
    )

# render metric breakdown
st.subheader("Perbandingan Metrik per Model")

c1, c2, c3, c4, c5 = st.columns(5)

for widget, metric in zip([c1, c2, c3, c4, c5], selected_metrics):
    with widget:
        label = metric.upper()
        st.caption(label)
        render_single_metric_bar(metrics, metric, selected_models)

# render table performance
table, radar, best = st.columns(3)

with table:
    st.subheader("Table Performa Model")

    display = metrics.loc[
        [metric for metric in selected_models if metric in metrics.index],
        selected_metrics,
    ].copy()
    display.columns = [c.upper() for c in display.columns]

    if display.empty:
        st.info("No models selected.")
    else:
        st.dataframe(
            display.round(6).style.apply(highlight_model_rows, axis=1),
            width="stretch",
        )

with radar:
    st.subheader("Perbandingan Metrik")
    render_metrics_line_chart(
        metrics,
        selected_models,
        selected_metric_cols=selected_metrics,
    )

with best:
    st.subheader("Model terbaik")

    color_prefix = {
        "ARIMA": ":blue",
        "LSTM": ":orange",
        "GRU": ":green",
    }.get(best_model, "")

    label_str = "%s[%s]" % (color_prefix, best_model) if color_prefix else best_model
    st.header(label_str)
    st.caption("Model dengan RMSE terendah")
