# Vercel deployment

## Architecture
- Static frontend: `public/`
- FastAPI ASGI API: `api/index.py` (imports `backend.main:app`)
- Route mapping: `vercel.json` maps `/api/*` to the FastAPI function.
- The current burnout detector is a lightweight heuristic + VADER sentiment indicator. It is not a clinical assessment and does not use an LLM.

## Deploy
1. Push this branch to GitHub.
2. In Vercel, choose **Add New → Project** and import `Fahu783/agentic-ai-burnout-system`.
3. Select branch `vercel-deployment`.
4. Leave Framework Preset as **Other**. Leave Build Command empty. Set Output Directory to `public`; Root Directory is `./`.
5. Deploy. Test `https://YOUR-DEPLOYMENT.vercel.app/api/health` and submit a sample check-in in the UI.

## Environment and data
No API keys are required for the demo deployment. Firestore writes are disabled unless valid Google Application Default Credentials are available; Vercel deployments without credentials run without persistence. Do not commit service-account JSON or secrets. Do not collect identifying or sensitive journal text in an unauthenticated demo.

## Local test (PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn backend.main:app --reload --port 8000
```
Open `http://127.0.0.1:8000/docs` for API docs. The static frontend can be served from `public` with any static file server; on Vercel, frontend requests use the same-origin `/api/agent` endpoint.
