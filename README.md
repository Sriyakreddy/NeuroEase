
# NeuroEase — Full Project (Demo-ready)

This repository is a demo-ready scaffold for **NeuroEase**, an AI-powered accessibility & communication assistant.
It provides:
- Chrome Extension (popup + content script) to summarize/rewrite text and run axe-core WCAG audits.
- FastAPI backend with OpenAI integration to perform summarization and rewriting.
- Firestore (Firebase) persistence hooks to save reports (optional).
- Next.js dashboard scaffold for simple analytics and demo actions.

## What is included
- `extension/` — Chrome extension files (popup.html, background.js, content.js, manifest.json).
- `server/` — FastAPI server with endpoints `/api/summarize`, `/api/rewrite`, `/api/wcag` and Firestore save sample.
- `dashboard/` — Next.js minimal app to demonstrate calling the server.
- `.env.example` — environment variables template.

## Setup (Quick)
1. Copy `.env.example` to `.env` and fill OPENAI_API_KEY and FIREBASE_SERVICE_ACCOUNT_JSON path.
2. Start the backend:
```bash
cd server
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
3. Load the extension in Chrome (Developer mode → Load unpacked → choose `extension/` folder).
4. (Optional) Run dashboard:
```bash
cd dashboard
npm install
npm run dev
```

## Notes
- The OpenAI integration uses `openai` Python package. Replace models or adjust prompts as needed.
- The content script loads `axe-core` from CDN to perform accessibility audits of the current page and posts results to the popup.
- Firestore will only work if you set `FIREBASE_SERVICE_ACCOUNT_JSON` env var to your service account JSON file path.

## How to publish to GitHub
1. Create a new repository on GitHub called `neuroease`.
2. Push this folder to your repo:
```bash
git init
git add .
git commit -m "Initial NeuroEase scaffold"
git branch -M main
git remote add origin https://github.com/<YourUser>/neuroease.git
git push -u origin main
```
3. Update README with screenshots and a demo GIF to make it resume-ready.

## Resume bullet suggestion
"Built **NeuroEase** — a Chrome extension + web dashboard that simplifies web content for neurodivergent users using LLM summarization, tone rewriting, and WCAG 2.1 audits. Implemented FastAPI backend with OpenAI integration and Firestore persistence; demo-ready and published on GitHub."
