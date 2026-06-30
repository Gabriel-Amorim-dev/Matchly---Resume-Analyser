import streamlit as st
from models.analysis import ResumeAnalysis


def _tags(items: list[str], css_class: str) -> str:
    if not items:
        return '<span style="color:#3C4055; font-size:13px;">None identified</span>'
    return "".join(f'<span class="tag {css_class}">{item}</span>' for item in items)


def _card(header_class: str, icon: str, title: str, tags_html: str) -> str:
    return f"""
    <div class="result-card">
        <div class="card-header {header_class}">{icon} {title}</div>
        <div>{tags_html}</div>
    </div>
    """


def render_skill_cards(analysis: ResumeAnalysis) -> None:
    left, right = st.columns(2)

    with left:
        st.markdown(
            _card("green",  "✓", "Skills matched",
                  _tags(analysis.skills_matched, "tag-green")),
            unsafe_allow_html=True,
        )
        st.markdown(
            _card("violet", "↑", "Strengths",
                  _tags(analysis.strengths, "tag-violet")),
            unsafe_allow_html=True,
        )

    with right:
        st.markdown(
            _card("red",   "✕", "Missing keywords",
                  _tags(analysis.missing_keywords, "tag-red")),
            unsafe_allow_html=True,
        )
        st.markdown(
            _card("amber", "⚠", "Weaknesses",
                  _tags(analysis.weaknesses, "tag-amber")),
            unsafe_allow_html=True,
        )