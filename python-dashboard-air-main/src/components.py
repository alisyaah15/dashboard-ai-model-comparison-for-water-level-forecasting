import streamlit as st

from src.constants import WINDOW_OPTIONS, MODEL_LABELS

MODEL_COLOR_NAMES = {
    "pred_arima": "orange",
    "pred_lstm": "blue",
    "pred_gru": "green",
}


def overview_metric(key, value, description=""):
    """
    Render a metric card without border, using a material icon as the label prefix.

    The icon renders at text size inline with the label. The value is displayed
    as the main metric number, and description appears as the help tooltip.
    """
    st.metric(
        label=key,
        value=value,
        help=description if description else None,
        border=False,
    )


def window_segmented(key):
    """
    Render a segmented control for time window filtering.

    Returns the selected window label string, defaulting to 'All'.
    """
    selected = st.segmented_control(
        "Time Window",
        WINDOW_OPTIONS,
        default="All",
        selection_mode="single",
        key=key,
        label_visibility="collapsed",
    )
    return selected or "All"


def model_checkboxes(key_prefix):
    """
    Render one vertically-stacked checkbox per model, labelled in its model color.

    Returns a list of selected prediction column keys such as 'pred_arima'.
    """
    selected = []
    for col, label in MODEL_LABELS.items():
        color = MODEL_COLOR_NAMES.get(col, "gray")
        checked = st.checkbox(
            ":%s[%s]" % (color, label),
            value=True,
            key="%s_%s" % (key_prefix, col),
        )
        if checked:
            selected.append(col)
    return selected


def model_checkboxes_inline(key_prefix):
    """
    Render model checkboxes in a single horizontal row.

    Returns a list of selected prediction column keys.
    """
    cols = st.columns(len(MODEL_LABELS))
    selected = []
    for col_widget, (col_key, label) in zip(cols, MODEL_LABELS.items()):
        with col_widget:
            color = MODEL_COLOR_NAMES.get(col_key, "gray")
            checked = st.checkbox(
                ":%s[%s]" % (color, label),
                value=True,
                key="%s_%s" % (key_prefix, col_key),
            )
            if checked:
                selected.append(col_key)
    return selected
