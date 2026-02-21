# ATS Resume AI (MVP)

AI-powered ATS Resume Generator with FastAPI backend and React frontend.

## Features
- Upload resume (`.pdf` / `.docx`) and paste a job description.
- Resume parsing with section detection (`Skills`, `Experience`, `Projects`, `Education`).
- Skill extraction via curated taxonomy (`skills.json`).
- Weighted ATS score (hard skills > tools > soft skills).
- Missing keyword detection and truthful suggestions.
- LLM rewrite constrained to existing content only.
- Export optimized resume as DOCX or PDF.

## Project Structure
```text
ats-resume-ai/
  backend/
    app/
      main.py
      parser.py
      skills.py
      scorer.py
      rewriter.py
      exporter.py
      models.py
    requirements.txt
    README.md
  frontend/
    package.json
    vite.config.js
    tailwind.config.cjs
    postcss.config.cjs
    index.html
    src/
      main.jsx
      App.jsx
      styles.css
    README.md
  skills.json
  .env.example
  README.md
```

## Run Backend
- Windows PowerShell:
```powershell
cd ats-resume-ai\backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy ..\.env.example .env
# edit .env and set OPENAI_API_KEY
uvicorn app.main:app --reload --port 8000
```

- macOS/Linux:
```bash
cd ats-resume-ai/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp ../.env.example .env
# edit .env and set OPENAI_API_KEY
uvicorn app.main:app --reload --port 8000
```

## Run Frontend
- Windows PowerShell:
```powershell
cd ats-resume-ai\frontend
npm install
npm run dev
```

- macOS/Linux:
```bash
cd ats-resume-ai/frontend
npm install
npm run dev
```

## API Endpoints
- `POST /optimize`
  - multipart fields: `resume_file`, `jd_text`
  - response: `ats_score`, `matched_skills`, `missing_skills`, `rewritten_resume_text`, `truthful_addition_suggestions`
- `POST /export`
  - JSON: `rewritten_resume_text`, `format` (`pdf` | `docx`)
  - returns file stream
- `GET /health`

Swagger UI: `http://localhost:8000/docs`
