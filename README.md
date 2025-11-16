# Agentic AI for Reducing Student Burnout (Capstone - Option A)

This repository contains a ready-made project (frontend + backend) for the capstone:
- Frontend: Firebase-hosted Web App (HTML/CSS/JS)
- Backend: FastAPI (Python) with agent modules & tools (Firestore, Calendar, Journal Analyzer)

=== IMPORTANT ===
- This project includes placeholders for secrets and service account JSON files.
  Replace the placeholder values and add your credentials before running.
- The project demonstrates local development; adapt cloud deployment steps as needed.

## Folder structure
- frontend/         -> Firebase web app (index.html, app.js, style.css)
- backend/          -> FastAPI app and agent tools
- keys/             -> PLACEHOLDER for service account (add your JSON here)
- requirements.txt  -> Python dependencies
- README.md

## Quickstart (Local)

1. Install Python dependencies (recommend venv):
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Set environment variables (example):
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="./keys/service-account.json"
   export FIREBASE_API_KEY="YOUR_FIREBASE_API_KEY"
   export FIREBASE_AUTH_DOMAIN="your-project.firebaseapp.com"
   export FIREBASE_PROJECT_ID="your-project-id"
   ```
   On Windows (PowerShell), use `setx` or `$env:... = "..."`

3. Run backend:
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```

4. Serve frontend locally or deploy to Firebase hosting:
   - For local testing, open `frontend/index.html` in a browser (some Firebase auth features require hosting).
   - To deploy: install Firebase CLI and run `firebase deploy` after configuring the project.

## Notes
- Replace placeholder files in `keys/` and `frontend/app.js` firebaseConfig with your project details.
- Calendar & Firestore operations depend on proper Google Cloud IAM roles and enabled APIs.
- LLM calls are stubbed. Replace with Google GenAI or other LLM client code when ready.

Good luck with your capstone! 🎓
