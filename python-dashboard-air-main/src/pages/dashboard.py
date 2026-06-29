import streamlit as st

from src.filters import filter_by_window, filter_date, detect_interval
from src.charts import render_timeseries_chart, render_metrics_bar_chart
from src.components import window_segmented
from src.constants import METRIC_COLUMNS, MODEL_LABELS
from src.utils import is_range

# get data from session state
metrics = st.session_state.get("metrics")
predictions = st.session_state.get("predictions")

# get date range
date_min = predictions["datetime"].min().date()
date_max = predictions["datetime"].max().date()

# define header layouts
title, dateinput, reset = st.columns([6, 2, 1])

# set header
title.title("Prediksi Tinggi Muka Air")
title.caption("Dashboard Monitoring & Evaluasi Model")

# set date range input
date_range = dateinput.date_input(
    "Date range",
    value=(date_min, date_max),
    min_value=date_min,
    max_value=date_max,
    key="dashboard_daterange",
    label_visibility="collapsed",
)


# set reset button
if reset.button(":material/refresh:", key="dashboard_reset", help="Reset date range"):
    if "dashboard_daterange" in st.session_state:
        del st.session_state["dashboard_daterange"]
    st.rerun()

# get filtered data based on date range
start, end = date_range if is_range(date_range) else (date_min, date_max)
filtered_predictions = filter_date(predictions, start, end)

# set columns for metrics
rows, interval, range_date, level, highest, lowest = st.columns(6)

# get data for metric cards
latest_val = filtered_predictions["actual"].iloc[-1]
latest_ts = filtered_predictions["datetime"].iloc[-1].strftime("%d %b %H:%M")

max_idx = filtered_predictions["actual"].idxmax()
max_date = filtered_predictions["datetime"].iloc[max_idx]

min_idx = filtered_predictions["actual"].idxmin()
min_date = filtered_predictions["datetime"].iloc[min_idx]

rows.metric(
    label="Total Data",
    value=":material/water_drop: %d" % len(filtered_predictions),
    delta="baris data yang dipilih",
    delta_arrow="off",
    delta_color="blue",
    border=False,
)

interval.metric(
    label="Interval Data",
    value=":material/timer: %s" % detect_interval(predictions),
    delta="300 detik",
    delta_arrow="off",
    delta_color="green",
    border=False,
)


range_date.metric(
    label="Rentang Data",
    value=":material/calendar_today: %s"
    % "%s to %s"
    % (
        start.strftime("%d %b %Y"),
        end.strftime("%d %b %Y"),
    ),
    delta="rentang tanggal yang dipilih",
    delta_arrow="off",
    delta_color="blue",
    border=False,
)


level.metric(
    label="Data Terakhir",
    value=":material/water: %.2f m" % latest_val,
    delta=latest_ts,
    delta_arrow="off",
    delta_color="violet",
    border=False,
)


highest.metric(
    label="Data Tertinggi",
    value=":material/arrow_upward: %.2f m" % filtered_predictions["actual"].max(),
    delta=max_date.strftime("%d %b %H:%M"),
    delta_arrow="off",
    delta_color="green",
    border=False,
)

lowest.metric(
    label="Data Terendah",
    value=":material/arrow_downward: %.2f m" % filtered_predictions["actual"].min(),
    delta=min_date.strftime("%d %b %H:%M"),
    delta_arrow="off",
    delta_color="red",
    border=False,
)


# set columns for charts
left_col, right_col = st.columns(2)

# render line chart
with left_col:
    st.subheader("Perbadingan Aktual dan Prediksi")
    selected_window = window_segmented("dashboard_window")
    windowed_predictions = filter_by_window(filtered_predictions, selected_window)

    render_timeseries_chart(
        windowed_predictions,
        list(MODEL_LABELS.keys()),
        height=500,
    )

# render bar chart
with right_col:
    st.subheader("Performa Model")

    selected_perf_metrics = st.multiselect(
        label="Metrics",
        options=METRIC_COLUMNS,
        default=METRIC_COLUMNS,
        key="dashboard_perf_metrics",
        label_visibility="collapsed",
        format_func=lambda x: x.upper(),
    )

    render_metrics_bar_chart(
        metrics=metrics,
        selected_models=list(metrics.index),
        selected_metric_cols=selected_perf_metrics,
        height=500,
    )


# render raw data table
st.subheader("Data Tabel")

display_df = filtered_predictions.copy()
display_df["datetime"] = display_df["datetime"].dt.strftime("%Y-%m-%d %H:%M")

st.dataframe(
    display_df,
    width="stretch",
    height=320,
    hide_index=True,
    column_config={
        "datetime": st.column_config.TextColumn("Datetime"),
        "actual": st.column_config.NumberColumn("Actual (m)", format="%.4f"),
        "pred_arima": st.column_config.NumberColumn(
            "Arima Prediction (m)", format="%.4f"
        ),
        "pred_lstm": st.column_config.NumberColumn(
            "Lstm Prediction (m)", format="%.4f"
        ),
        "pred_gru": st.column_config.NumberColumn("Gru Prediction (m)", format="%.4f"),
    },
)
