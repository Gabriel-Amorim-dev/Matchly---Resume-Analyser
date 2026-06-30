import streamlit as st
from models.analysis import ResumeAnalysis
from components.score import render_score
from components.cards import render_skill_cards
from components.suggestions import render_summary, render_bullets, render_suggestions


def render_results(score: float, analysis: ResumeAnalysis) -> None:
    if analysis.error:
        st.error(f"Something went wrong: {analysis.error}")
        return

    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

    render_score(score)

    st.markdown("<br>", unsafe_allow_html=True)

    render_skill_cards(analysis)

    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

    render_summary(analysis)
    render_bullets(analysis)
    render_suggestions(analysis)