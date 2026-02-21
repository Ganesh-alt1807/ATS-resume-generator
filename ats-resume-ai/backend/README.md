# ATS Resume AI Backend

## Features
- Parses PDF/DOCX resumes into plain text and common sections.
- Extracts job and resume skills using a curated taxonomy (`skills.json`).
- Computes weighted ATS score (hard skills > tools > soft skills).
- Calls OpenAI to rewrite resumes for ATS-friendliness without fabricating experience.
- Exports optimized resumes as DOCX or PDF.

## Setup

### Windows PowerShell
```powershell
cd ats-resume-ai\backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy ..\.env.example .env
# Add your OPENAI_API_KEY in backend/.env
uvicorn app.main:app --reload --port 8000
```

### macOS/Linux
```bash
cd ats-resume-ai/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp ../.env.example .env
# Add your OPENAI_API_KEY in backend/.env
uvicorn app.main:app --reload --port 8000
```

## API
- `POST /optimize` (multipart form): `resume_file`, `jd_text`
- `POST /export` (JSON): `rewritten_resume_text`, `format` (`pdf` or `docx`)
- `GET /health`

Swagger docs: `http://localhost:8000/docs`
