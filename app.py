"""ML Intelligence Lab - Model Selection & Evaluation Simulator.  Run with:  streamlit run app.py"""
import warnings
import streamlit as st

warnings.filterwarnings("ignore")
st.set_page_config(page_title="ML Intelligence Lab", page_icon="🧠", layout="wide", initial_sidebar_state="expanded")

from views import common
from views import dashboard, library, selection, benchmark, bias_variance, metrics_page, score_page, verification

ROUTES = {
    "Dashboard": dashboard.render, "Case Study Library": library.render, "Model Selection": selection.render,
    "Model Benchmarking": benchmark.render, "Bias-Variance Simulator": bias_variance.render, "Evaluation Metrics": metrics_page.render,
    "Score & Progress": score_page.render, "Verification & Analysis": verification.render,
}

common.init_state()
st.markdown(common.CSS, unsafe_allow_html=True)
common.sidebar()
try:
    ROUTES[st.session_state.page]()
except Exception as exc:   # keep the app alive: show a friendly message instead of a crash
    st.error(f"Something went wrong on this page: {exc}")
    st.exception(exc)
