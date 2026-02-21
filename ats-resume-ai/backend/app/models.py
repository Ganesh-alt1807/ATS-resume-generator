from pydantic import BaseModel, Field
from typing import List, Literal


class OptimizeResponse(BaseModel):
    ats_score: float = Field(ge=0, le=100)
    matched_skills: List[str]
    missing_skills: List[str]
    rewritten_resume_text: str
    truthful_addition_suggestions: List[str] = []


class ExportRequest(BaseModel):
    rewritten_resume_text: str = Field(min_length=1)
    format: Literal["pdf", "docx"]
