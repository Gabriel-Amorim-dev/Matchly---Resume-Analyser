import logging
import streamlit as st

from config import APP_NAME, APP_ICON
from styles.loader import load_css
from components.hero import render_hero
from components.inputs import render_inputs
from components.results import render_results
from service.resume_service import run_analysis

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
)

st.set_page_config(
    page_title=f"{APP_NAME} — Resume Intelligence",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_css()

if "score"    not in st.session_state: st.session_state.score    = None
if "analysis" not in st.session_state: st.session_state.analysis = None

render_hero()

resume, job, analyze = render_inputs()

if analyze:
    if not resume.strip() or not job.strip():
        st.warning("Please paste both your resume and the job description before analyzing.")
    else:
        with st.spinner("Matchly is reading your resume…"):
            st.session_state.score, st.session_state.analysis = run_analysis(resume, job)

if st.session_state.analysis is not None:
    render_results(st.session_state.score, st.session_state.analysis)