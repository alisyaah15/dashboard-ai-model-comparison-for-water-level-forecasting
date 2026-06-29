import pandas as pd
import streamlit as st


@st.cache_data
def filter_date(df, start, end):
    """Return rows of df where the datetime column falls within [start, end]."""
    mask = (df["datetime"].dt.date >= start) & (df["datetime"].dt.date <= end)
    return df[mask].reset_index(drop=True)


@st.cache_data
def filter_by_window(df, window_label):
    """Return a copy of df filtered to a named recency window from its max datetime."""
    last = df["datetime"].max()
    deltas = {
        "Last 1 Hour": pd.Timedelta(hours=1),
        "Last 6 Hours": pd.Timedelta(hours=6),
        "Last 1 Day": pd.Timedelta(days=1),
        "Last 30 Days": pd.Timedelta(days=30),
    }

    delta = deltas.get(window_label)
    if delta is None:
        return df
    return df[df["datetime"] >= last - delta].reset_index(drop=True)


def detect_interval(df):
    """Infer a human-readable sampling interval from the first two rows."""
    delta = df["datetime"].iloc[1] - df["datetime"].iloc[0]
    total_seconds = int(delta.total_seconds())
    if total_seconds < 60:
        return "%d seconds" % total_seconds
    if total_seconds < 3600:
        return "%d minutes" % (total_seconds // 60)
    return "%d hours" % (total_seconds // 3600)
