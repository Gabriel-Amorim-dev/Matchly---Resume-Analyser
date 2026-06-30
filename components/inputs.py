import streamlit as st

def render_inputs() -> tuple[str, str, bool]:
    st.markdown('<div class="content-area">', unsafe_allow_html=True)

    col1, _, col2 = st.columns([1, 0.04, 1])

    with col1:
        st.markdown('<div class="panel-label">Your Resume</div>', unsafe_allow_html=True)
        resume = st.text_area(
            label="resume",
            placeholder="Paste your resume here — work experience, skills, education…",
            height=320,
            key="resume_input",
        )

    with col2:
        st.markdown('<div class="panel-label">Job Description</div>', unsafe_allow_html=True)
        job = st.text_area(
            label="job_desc",
            placeholder="Paste the full job description here, including requirements and responsibilities…",
            height=320,
            key="job_input",
        )

    st.markdown("<br>", unsafe_allow_html=True)

    _, btn_col, _ = st.columns([1, 2, 1])
    with btn_col:
        clicked = st.button("⚡ Analyze my match", type="primary", use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)

    return resume, job, clicked