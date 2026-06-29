import streamlit as st

from src.data import load_metrics, load_predictions

# set header metdata
st.set_page_config(
    layout="wide",
    page_icon="💧",
    page_title="Prediksi Tinggi Muka Air",
    initial_sidebar_state="expanded",
)

# set sidebar styling
st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {
        background-color: #011230;
    }
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    [data-testid="stSidebarNavLink"] {
        padding: 0.5rem 1rem !important;
    }
    [data-testid="stCaptionContainer"],
    [data-testid="stMetricLabel"] {
        color: black !important;
        opacity: 1 !important; 

        & p {
            font-weight: 500 !important;
        }
    }
    section[data-testid="stSidebar"] > div {
        display: flex;
        flex-direction: column;
    }
    div[data-testid="stSidebarUserContent"] {
        order: 1;
        padding-bottom: 1rem !important;
    }
    div[data-testid="stSidebarNav"] {
        order: 2;
    }
    span[data-testid="stIconMaterial"] {
        font-size: 1.25rem !important;
        font-weight: 400 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# set sidebar title
st.sidebar.image(
    "logo.png",
    width=80,
)
st.sidebar.title("Prediksi Tinggi Muka Air")
st.sidebar.caption(
    "Aplikasi ini dikembangkan untuk memprediksi dan mernbandingkan tinggi muka air menggunakan berbagai model machine learning dan time series."
)


# set session state
metrics = load_metrics()
predictions = load_predictions()

st.session_state.setdefault("metrics", metrics)
st.session_state.setdefault("predictions", predictions)

# set navigations
pages = [
    st.Page(
        "src/pages/dashboard.py",
        title="Dashboard",
        icon=":material/home:",
    ),
    st.Page(
        "src/pages/time_series.py",
        title="Time Series",
        icon=":material/timeline:",
    ),
    st.Page(
        "src/pages/model_performance.py",
        title="Model Performance",
        icon=":material/bar_chart:",
    ),
]

pg = st.navigation(pages)
pg.run()
