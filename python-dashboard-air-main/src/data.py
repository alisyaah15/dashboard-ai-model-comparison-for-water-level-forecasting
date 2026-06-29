import pandas as pd
import streamlit as st

from src.constants import RAW_PATH, METRICS_PATH, PREDICTIONS_PATH


@st.cache_data
def load_metrics():
    """Load the model evaluation metrics table indexed by model name."""
    return pd.read_csv(METRICS_PATH).set_index("model")


@st.cache_data
def load_raw():
    """Load and parse the raw water level time series from disk."""
    df = pd.read_csv(
        RAW_PATH,
        parse_dates=[
            "datetime",
        ],
    )

    return df.sort_values("datetime").reset_index(drop=True)


@st.cache_data
def load_predictions():
    """Load model predictions aligned to the test set datetimes."""
    df = pd.read_csv(
        PREDICTIONS_PATH,
        parse_dates=[
            "datetime",
        ],
    )

    return df.sort_values("datetime").reset_index(drop=True)
