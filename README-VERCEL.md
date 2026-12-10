# MindHarbor — Vercel deployment

## Architecture
- Static frontend: `public/` (served by Vercel's CDN).
- FastAPI application: root `app.py`, importing `backend.main:app`.
- API endpoints: `GET /api/health`, `POST /api/agent`.
- No API keys, database, or credentials are required for the demo. Check-ins are processed in memory and are not persisted.

## Deploy from GitHub
1. Open https://vercel.com/new and sign in.
2. Import `Fahu783/agentic-ai-burnout-system`.
3. Select the `vercel-deployment` branch.
4. Let Vercel detect FastAPI. Do not set a custom Build Command, Output Directory, or Root Directory.
5. Click **Deploy**.
6. When deployment completes, open the generated domain. Test `https://YOUR-DOMAIN/api/health`; it should return JSON with status `ok`. Then submit a sample check-in on the home page.

## Deploy using PowerShell (alternative)
From the folder where you want the project:
```powershell
git clone --branch vercel-deployment https://github.com/Fahu783/agentic-ai-burnout-system.git
cd agentic-ai-burnout-system
npm install -g vercel
vercel login
vercel
```
The first `vercel` command creates a preview deployment. To publish production:
```powershell
vercel --prod
```

## Local API test (PowerShell)
Use Python 3.12 or newer:
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload --port 8000
```
The API docs are at `http://127.0.0.1:8000/docs`. For a production-like local preview including the static frontend, use `vercel dev` after running `vercel login` and linking the project.

## Important limitations
- The stress indicator uses VADER sentiment and keyword heuristics. It is not a clinically validated burnout model or diagnosis.
- The original Firebase login, Firestore persistence, Google Calendar integration, and LLM calls were placeholders/incomplete; they are intentionally not enabled in this demo deployment.
- Do not enter names, contact details, or sensitive personal journal information. This demo is unauthenticated, does not save your check-ins, and is not a substitute for professional care or emergency support.
