import os

from google import genai
from google.genai import errors, types
from pydantic import BaseModel, Field

from prompts import SYSTEM_PROMPT, build_prompt


# These classes tell Gemini the exact JSON shape we want back.
class MatchedSkill(BaseModel):
    skill: str
    basis: str
    evidence: str


class MissingSkill(BaseModel):
    skill: str
    reason: str


class Analysis(BaseModel):
    resume_summary: str
    match_score: int = Field(ge=0, le=100)
    matching_skills: list[MatchedSkill]
    missing_skills: list[MissingSkill]
    relevant_projects_experience: list[str]
    technical_strengths: list[str]
    areas_to_improve: list[str]
    resume_suggestions: list[str]
    interview_tips: list[str]
    final_assessment: str


def analyze(resume_text, job_description):
    """Send resume + JD to Gemini. Returns an Analysis, or raises RuntimeError with a friendly message."""
    if not resume_text.strip() or not job_description.strip():
        raise RuntimeError("Both the resume text and the job description are required.")
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("API key missing. Add GEMINI_API_KEY to your .env file.")
    model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=model,
            contents=build_prompt(resume_text, job_description),
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
                response_schema=Analysis,
            ),
        )
        return Analysis.model_validate_json(response.text or "")
    except errors.APIError as e:
        message = str(e).lower()
        if e.code in (401, 403) or "api key" in message:
            raise RuntimeError("Invalid API key, or it lacks access. Check your .env file.")
        if e.code == 429:
            raise RuntimeError("Free quota reached. Wait a while, or set GEMINI_MODEL=gemini-3.5-flash-lite.")
        if e.code == 404:
            raise RuntimeError(f"Model '{model}' is not available. Change GEMINI_MODEL in .env.")
        raise RuntimeError(f"Gemini service error ({e.code}). Please try again.")
    except ValueError:
        raise RuntimeError("The AI returned an incomplete answer. Please click Analyze again.")
    except Exception:
        raise RuntimeError("Network error. Check your internet connection and try again.")
