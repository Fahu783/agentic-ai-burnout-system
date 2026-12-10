# MindHarbor — Vercel deployment

## Architecture
- Static frontend: `public/` (served by Vercel's CDN).
- FastAPI application: root `app.py`, importing `backend.main:app`.
- API endpoints: `GET /api/health`, `POST /api/agent`.
- No database or credentials are required for the demo. Each request is processed in memory; check-ins are not persisted.

## Deploy from GitHub
1. Open https://vercel.com/new and sign in.
2. Import the repository `Fahu783/agentic-ai-burnout-system`.
3. Choose branch `vercel-deployment` for this prepared version.
4. Framework Preset: **Other** (or allow Vercel to detect FastAPI).
5. Leave Build Command and Output Directory empty/default. Do not set the Root Directory to `public`.
6. Click **Deploy**.
7. When deployment completes, open the generated domain and test the check-in. Also open `https://YOUR-DOMAIN/api/health`; it should return JSON with status `ok`.

## Deploy using PowerShell (alternative)
Install Node.js first, then run:
```powershell
npm install -g vercel
cd C:\Users\$env:USERNAME\agentic-ai-burnout-system
vercel login
vercel
```
Follow the prompts, then publish production with:
```powershell
vercel --prod
```

## Local test (PowerShell)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload --port 8000
```
Open `http://127.0.0.1:8000/` for the static page when using Vercel CLI (`vercel dev`); for a plain Uvicorn run, serve the `public` folder separately or use the API docs at `http://127.0.0.1:8000/docs`. The easiest Vercel-like local test is `vercel dev`.

## Important limitations
- The current detector uses VADER sentiment and keyword heuristics. It is a demo signal, not a clinically validated burnout model or diagnosis.
- The original Firebase login, Firestore persistence, Google Calendar integration, and LLM calls were incomplete/placeholders. They are not enabled in this deployment branch.
- Do not enter names, contact details, or sensitive personal journal information. This demo does not provide clinical care or emergency support.
