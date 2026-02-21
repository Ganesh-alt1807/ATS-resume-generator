import os
from typing import List

from openai import OpenAI


def rewrite_resume_with_llm(
    original_resume_text: str,
    jd_text: str,
    missing_skills: List[str],
) -> str:
    """Rewrite resume for ATS alignment while preserving factual accuracy."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY is not set.")

    client = OpenAI(api_key=api_key)

    system_prompt = (
        "You are an expert ATS resume editor. "
        "Do not invent experience. "
        "Rewrite only what exists. "
        "Keep an ATS-safe plain text structure with headings and bullet points. "
        "Preserve factual content, chronology, employers, roles, projects, and metrics exactly as provided. "
        "Return only the rewritten resume text."
    )

    user_prompt = f"""
Job Description:
{jd_text}

Original Resume:
{original_resume_text}

Missing JD skills (for optional truthful inclusion only):
{', '.join(missing_skills) if missing_skills else 'None'}

Instructions:
- Improve clarity, keyword alignment, and bullet phrasing for ATS.
- Do not add claims, technologies, achievements, or responsibilities not present in the original resume.
- You may reorder and tighten wording, but keep content faithful.
- If a missing skill is not evidenced, do not insert it as experience.
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
    )

    rewritten = response.output_text.strip()
    if not rewritten:
        raise ValueError("LLM returned an empty rewrite.")

    return rewritten
