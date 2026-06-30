import streamlit as st
from config import APP_TAGLINE, APP_DESC


def render_hero() -> None:
    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-badge">⚡ AI-powered resume intelligence</div>
            <div class="hero-title">Find your <span>match</span>.</div>
            <p class="hero-subtitle">{APP_DESC}</p>
            
        </div>
        """,
        unsafe_allow_html=True,
    )