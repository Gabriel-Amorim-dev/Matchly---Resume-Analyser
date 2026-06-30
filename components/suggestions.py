import streamlit as st
from models.analysis import ResumeAnalysis


def _section_label(text: str) -> str:
    return f'<div class="section-label">{text}</div>'

def render_summary(analysis: ResumeAnalysis) -> None:
    if not analysis.suggested_professional_summary:
        return
    st.markdown(_section_label("✦ Suggested professional summary"), unsafe_allow_html=True)
    st.markdown(
        f'<div class="prose-block">{analysis.suggested_professional_summary}</div>',
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)

def render_bullets(analysis: ResumeAnalysis) -> None:
    if not analysis.rewritten_bullet_points:
        return
    st.markdown(_section_label("✎ Rewritten bullet points"), unsafe_allow_html=True)
    for bullet in analysis.rewritten_bullet_points:
        st.markdown(
            f"""
            <div class="bullet-item">
                <span class="bullet-dot">›</span>
                <span>{bullet}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("<br>", unsafe_allow_html=True)

def render_suggestions(analysis: ResumeAnalysis) -> None:
    if not analysis.overall_improvement_suggestions:
        return
    st.markdown(_section_label("💡 Overall improvement suggestions"), unsafe_allow_html=True)
    st.markdown(
        f'<div class="prose-block">{analysis.overall_improvement_suggestions}</div>',
        unsafe_allow_html=True,
    )