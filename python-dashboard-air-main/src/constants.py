MODEL_COLORS = {
    "actual": "#94a3b8",
    "pred_arima": "#0b6bdf",
    "pred_lstm": "#ff7b01",
    "pred_gru": "#229535",
}

MODEL_LABELS = {
    "pred_arima": "ARIMA",
    "pred_lstm": "LSTM",
    "pred_gru": "GRU",
}

METRIC_COLUMNS = [
    "mae",
    "rmse",
    "mape",
    "r2",
    "nse",
]

WINDOW_OPTIONS = [
    "Last 1 Hour",
    "Last 6 Hours",
    "Last 1 Day",
    "Last 30 Days",
    "All",
]

MODEL_ROW_COLORS = {
    "ARIMA": "#0b6bdf22",
    "LSTM": "#ff7b0122",
    "GRU": "#22953522",
}

RAW_PATH = "outputs/cleaned.csv"
METRICS_PATH = "outputs/metrics.csv"
PREDICTIONS_PATH = "outputs/predictions.csv"
