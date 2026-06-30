import math
import streamlit as st
from config import HIGH_MATCH, MEDIUM_MATCH, SUCCESS, WARNING, ERROR


def _score_meta(score: int) -> tuple[str, str, str]:
    if score >= HIGH_MATCH:
        return SUCCESS, "Strong match", SUCCESS
    if score >= MEDIUM_MATCH:
        return WARNING, "Partial match", WARNING
    return ERROR, "Needs work", ERROR


def render_score(score: float) -> None:
    score_int = int(score)
    ring_color, verdict, verdict_color = _score_meta(score_int)

    circumference = 2 * math.pi * 54
    dash    = circumference * score_int / 100
    gap_val = circumference - dash
    offset  = circumference * 0.25

    st.markdown(
        f"""
        <div class="score-wrapper">
            <svg width="160" height="160" viewBox="0 0 160 160">
                <circle cx="80" cy="80" r="54" fill="none"
                    stroke="#1F2230" stroke-width="10"/>
                <circle cx="80" cy="80" r="54" fill="none"
                    stroke="{ring_color}" stroke-width="10"
                    stroke-linecap="round"
                    stroke-dasharray="{dash:.2f} {gap_val:.2f}"
                    stroke-dashoffset="{offset:.2f}"
                    style="transition: stroke-dasharray 1s ease;"/>
                <text x="80" y="74" text-anchor="middle"
                    font-family="Space Grotesk, sans-serif"
                    font-size="32" font-weight="700" fill="{ring_color}">{score_int}%</text>
                <text x="80" y="96" text-anchor="middle"
                    font-family="Inter, sans-serif"
                    font-size="12" fill="#8A8FA8">match score</text>
            </svg>
            <div style="font-family:'Space Grotesk',sans-serif; font-size:18px;
                        font-weight:600; color:{verdict_color}; margin-top:8px;">
                {verdict}
            </div>
            <div style="font-size:13px; color:#8A8FA8; margin-top:4px;">
                TF-IDF similarity against job description
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )