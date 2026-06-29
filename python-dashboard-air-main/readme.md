# Dashboard Tinggi Muka Air

A Streamlit dashboard for monitoring water level sensor data and evaluating the performance of three forecasting models: ARIMA, LSTM, and GRU.

## Data

Place the following files in the `outputs/` directory before running:

| File | Description |
|------|-------------|
| `cleaned.csv` | Full cleaned time series with columns `datetime, level` |
| `predictions.csv` | Test set predictions with columns `datetime, actual, pred_arima, pred_lstm, pred_gru` |
| `metrics.csv` | Model evaluation metrics with columns `model, mae, rmse, mape, r2, nse, train_time` |

## Running

```
streamlit run main.py
```

## Pages

### Dashboard
Overview of the full dataset. Shows summary metrics (total data points, sampling interval, date range, latest water level, min/max), a layered time series chart with window filter, a model performance bar chart, and the raw data table.

### Time Series
Detailed view of actual vs predicted water levels. Includes date range and window filters, model toggles, latest value cards per model, difference indicators, and an expanded error statistics table.

### Model Performance
Side-by-side model comparison. Shows individual metric bar charts for all five evaluation metrics, a performance data table, a normalised radar chart, and a best model summary card. Charts can be downloaded individually or as a zip.
