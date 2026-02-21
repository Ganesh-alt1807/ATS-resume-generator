import io
import re
from typing import Dict

import pdfplumber
from docx import Document

SECTION_HEADERS = [
    "skills",
    "technical skills",
    "experience",
    "work experience",
    "professional experience",
    "projects",
    "education",
]


def parse_pdf(file_bytes: bytes) -> str:
    """Extract text from a PDF file."""
    text_chunks = []
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text_chunks.append(page_text)
    return "\n".join(text_chunks).strip()


def parse_docx(file_bytes: bytes) -> str:
    """Extract text from a DOCX file."""
    doc = Document(io.BytesIO(file_bytes))
    return "\n".join(paragraph.text for paragraph in doc.paragraphs if paragraph.text).strip()


def parse_sections(text: str) -> Dict[str, str]:
    """Parse major resume sections by common headings."""
    sections = {"skills": "", "experience": "", "projects": "", "education": "", "other": ""}
    current = "other"

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        normalized = re.sub(r"[^a-z ]", "", line.lower()).strip()

        if normalized in {"skills", "technical skills"}:
            current = "skills"
            continue
        if normalized in {"experience", "work experience", "professional experience"}:
            current = "experience"
            continue
        if normalized == "projects":
            current = "projects"
            continue
        if normalized == "education":
            current = "education"
            continue

        sections[current] = (sections[current] + "\n" + line).strip()

    return sections


def parse_resume(file_bytes: bytes, filename: str) -> Dict[str, str]:
    """Parse resume into text and sections from PDF or DOCX."""
    ext = filename.lower().split(".")[-1]
    if ext == "pdf":
        full_text = parse_pdf(file_bytes)
    elif ext == "docx":
        full_text = parse_docx(file_bytes)
    else:
        raise ValueError("Unsupported file type. Please upload PDF or DOCX.")

    return {"full_text": full_text, "sections": parse_sections(full_text)}
