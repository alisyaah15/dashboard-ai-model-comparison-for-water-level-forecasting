import pandas as pd
import streamlit as st

from src.filters import filter_by_window, filter_date
from src.charts import render_timeseries_chart
from src.components import window_segmented, model_checkboxes
from src.transforms import highlight_model_rows, best_model_by_rmse
from src.constants import MODEL_LABELS, METRIC_COLUMNS
from src.utils import is_range

# get data from session state
metrics = st.session_state.get("metrics")
predictions = st.session_state.get("predictions")

# get date range
date_min = predictions["datetime"].min().date()
date_max = predictions["datetime"].max().date()

# define header layouts
st.title("Time Series Analysis")
st.caption("Visualisasi data aktual dan prediksi tinggi muka air")

# define filters grid
window, model_filter = st.columns(2)

with window:
    window.caption("Rentang Waktu")
    selected_window = window_segmented("ts_window")
    date_range = window.date_input(
        "Date range",
        value=(date_min, date_max),
        min_value=date_min,
        max_value=date_max,
        key="ts_daterange",
        label_visibility="collapsed",
    )

with model_filter:
    model_filter.caption("Model yang ditampilkan")
    selected_cols = model_checkboxes("ts")

# get filtered data based on date range
start, end = date_range if is_range(date_range) else (date_min, date_max)
filtered_predictions = filter_date(predictions, start, end)
windowed_predictions = filter_by_window(filtered_predictions, selected_window)

# render line chart
st.subheader("Perbandingan Aktual vs Prediksi")
render_timeseries_chart(
    windowed_predictions,
    selected_cols,
    height=500,
)

# render latest value metrics
st.subheader("Data terbaru")

latest_actual = windowed_predictions["actual"].iloc[-1]
latest_date = windowed_predictions["datetime"].iloc[-1].strftime("%d %b %Y %H:%M")
latest_preds = {col: windowed_predictions[col].iloc[-1] for col in MODEL_LABELS}

best = best_model_by_rmse(metrics)
actual, arima, lstm, gru, c5 = st.columns(5)

actual.metric(
    label="TMA Aktual terbaru",
    value="%.2f m" % latest_actual,
    delta=latest_date,
    delta_arrow="off",
    delta_color="blue",
    border=False,
)

pred_arima = latest_preds.get("pred_arima")
arima.metric(
    label="Prediksi ARIMA terbaru",
    value="%.2f m" % pred_arima if pred_arima is not None else "-",
    delta=latest_date,
    delta_arrow="off",
    delta_color="blue",
    border=False,
)

pred_lstm = latest_preds.get("pred_lstm")
lstm.metric(
    label="Prediksi LSTM terbaru",
    value="%.2f m" % pred_lstm if pred_lstm is not None else "-",
    delta=latest_date,
    delta_arrow="off",
    delta_color="orange",
    border=False,
)

pred_gru = latest_preds.get("pred_gru")
gru.metric(
    label="Prediksi GRU terbaru",
    value="%.2f m" % pred_gru if pred_gru is not None else "-",
    delta=latest_date,
    delta_arrow="off",
    delta_color="green",
    border=False,
)


c5.metric(
    label="Model Terbaik",
    value=best,
    delta="RMSE terendah: %.4f" % metrics.loc[best, "rmse"],
    delta_arrow="off",
    delta_color="red",
    border=False,
)

# render summary metrics
st.subheader("Ringkasan Statistik")

if len(windowed_predictions):
    rows = []
    for col, label in MODEL_LABELS.items():
        residuals = (windowed_predictions["actual"] - windowed_predictions[col]).abs()
        row = {
            "Model": label,
            "Mean": round(residuals.mean(), 6),
            "Max": round(residuals.max(), 6),
            "Min": round(residuals.min(), 6),
            "Std": round(residuals.std(), 6),
        }
        for m in METRIC_COLUMNS:
            if label in metrics.index:
                row[m.upper()] = round(metrics.loc[label, m], 6)
        rows.append(row)

    stats_df = pd.DataFrame(rows).set_index("Model")
    st.dataframe(stats_df.style.apply(highlight_model_rows, axis=1), width="stretch")
