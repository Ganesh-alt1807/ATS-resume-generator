import traceback
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from dotenv import load_dotenv
import io

from .models import ExportRequest, OptimizeResponse
from .parser import parse_resume
from .skills import extract_skills_by_category, load_skills_taxonomy
from .scorer import build_truthful_suggestions, matched_and_missing, score_ats
from .rewriter import rewrite_resume_with_llm
from .exporter import export_docx, export_pdf

load_dotenv()

app = FastAPI(
    title="ATS Resume AI API",
    description="Upload a resume and JD to score ATS match and generate an ATS-friendly rewrite.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/optimize", response_model=OptimizeResponse)
async def optimize_resume(
    resume_file: UploadFile = File(..., description="Resume file in PDF or DOCX format"),
    jd_text: str = Form(..., min_length=20, description="Job description text"),
):
    try:
        file_bytes = await resume_file.read()
        parsed = parse_resume(file_bytes, resume_file.filename or "resume.pdf")

        taxonomy = load_skills_taxonomy()
        resume_skills = extract_skills_by_category(parsed["full_text"], taxonomy)
        jd_skills = extract_skills_by_category(jd_text, taxonomy)

        ats_score = score_ats(resume_skills, jd_skills)
        matched, missing = matched_and_missing(resume_skills, jd_skills)
        rewritten = rewrite_resume_with_llm(parsed["full_text"], jd_text, missing)

        return OptimizeResponse(
            ats_score=ats_score,
            matched_skills=matched,
            missing_skills=missing,
            rewritten_resume_text=rewritten,
            truthful_addition_suggestions=build_truthful_suggestions(missing),
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Failed to optimize resume.") from exc


@app.post("/export")
async def export_resume(payload: ExportRequest):
    try:
        if payload.format == "docx":
            file_bytes = export_docx(payload.rewritten_resume_text)
            media_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            filename = "optimized_resume.docx"
        else:
            file_bytes = export_pdf(payload.rewritten_resume_text)
            media_type = "application/pdf"
            filename = "optimized_resume.pdf"

        return StreamingResponse(
            io.BytesIO(file_bytes),
            media_type=media_type,
            headers={"Content-Disposition": f"attachment; filename={filename}"},
        )
    except Exception as exc:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Failed to export resume.") from exc


@app.get("/health")
def health():
    return {"status": "ok"}
