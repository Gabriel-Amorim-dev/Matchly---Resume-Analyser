import logging
from models.analysis import ResumeAnalysis
from analyzer import calculate_match_score, analyze_resume

logger = logging.getLogger(__name__)

def run_analysis(resume: str, job: str) -> tuple[float, ResumeAnalysis]:
    logger.info("Starting resume analysis")
    try:
        score = calculate_match_score(resume, job)
        logger.info("Match score calculated: %.1f%%", score)
    except Exception as exc:
        logger.error("Score calculation failed: %s", exc)
        score = 0.0

    try:
        raw = analyze_resume(resume, job)
        analysis = ResumeAnalysis.from_dict(raw)
        logger.info("AI analysis complete")
    except Exception as exc:
        logger.error("AI analysis failed: %s", exc)
        analysis = ResumeAnalysis(error=str(exc))

    return score, analysis