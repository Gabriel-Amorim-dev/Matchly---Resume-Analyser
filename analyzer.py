import os
import json
from os import getenv

from dotenv import load_dotenv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from groq import Groq

load_dotenv()

client = Groq(api_key=getenv("GROQ_API_KEY"))

def calculate_match_score(resume_text, job_desc_text):
    if not resume_text.strip() or not job_desc_text.strip():
        return 0.0
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform([resume_text, job_desc_text])
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    return round(similarity[0][0] * 100, 2)

def analyze_resume(resume_text, job_desc_text):
    print("=" * 40)
    print(f"Resume length: {len(resume_text)} chars")
    print(f"Job desc length: {len(job_desc_text)} chars")
    print(f"API key present: {bool(os.getenv('GROQ_API_KEY'))}")
    print("=" * 40)

    prompt = f"""
You are an expert technical recruiter and resume writer.
Analyze the following resume against the provided job description.
Provide a structured JSON output with the exact following keys:
- "missing_keywords": an array of important keywords or skills from the job description missing in the resume.
- "skills_matched": an array of skills present in both the resume and the job description.
- "strengths": an array of strengths of the resume for this role.
- "weaknesses": an array of weaknesses or areas of improvement.
- "rewritten_bullet_points": an array of suggested rewritten bullet points optimized for this job description.
- "suggested_professional_summary": a suggested professional summary paragraph tailored for this job.
- "overall_improvement_suggestions": a paragraph summarizing overall advice for improving this resume for this specific job.

Return ONLY valid JSON, with no markdown, no code fences, no explanation.

Job Description:
\"\"\"{job_desc_text}\"\"\"

Resume:
\"\"\"{resume_text}\"\"\"
"""
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert technical recruiter. Respond exclusively with raw valid JSON. No markdown, no code fences, no extra text."
                },
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
        )

        content = response.choices[0].message.content

        print(f"Raw response content: {repr(content[:200]) if content else 'EMPTY/NONE'}")

        if not content or not content.strip():
            return {"error": "Empty response received from Groq API."}

        cleaned = content.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("```", 2)[-1] if cleaned.count("```") == 1 else cleaned
            lines = cleaned.splitlines()

            if lines and lines[0].startswith("```"):
                lines = lines[1:]

            if lines and lines[-1].strip() == "```":
                lines = lines[:-1]
            cleaned = "\n".join(lines).strip()

        return json.loads(cleaned)

    except json.JSONDecodeError as e:
        print(f"JSON parse error: {e}")
        print(f"Content that failed to parse: {repr(content[:500])}")
        return {"error": f"Failed to parse Groq response as JSON: {e}"}
    except Exception as e:
        print(f"Unexpected error: {e}")
        return {"error": str(e)}