
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
import os
from services.openai_service import summarize_text, rewrite_text
from services.wcag_scan import run_wcag_sample
from db.firebase_client import save_report_sample

app = FastAPI(title='NeuroEase API (demo)')

class TextIn(BaseModel):
    text: str
    style: str = None

@app.post('/api/summarize')
async def summarize(payload: TextIn):
    if not payload.text:
        raise HTTPException(status_code=400, detail='text required')
    summary = await summarize_text(payload.text)
    # save to firebase (optional)
    try:
        save_report_sample({'type':'summary', 'text': payload.text, 'summary': summary})
    except Exception:
        pass
    return {'summary': summary}

@app.post('/api/rewrite')
async def rewrite(payload: TextIn):
    if not payload.text:
        raise HTTPException(status_code=400, detail='text required')
    style = payload.style or 'professional'
    rewrite = await rewrite_text(payload.text, style)
    try:
        save_report_sample({'type':'rewrite', 'text': payload.text, 'rewrite': rewrite, 'style': style})
    except Exception:
        pass
    return {'rewrite': rewrite}

@app.get('/api/wcag')
async def wcag_demo():
    # returns a sample WCAG report for the demo
    report = run_wcag_sample()
    try:
        save_report_sample({'type':'wcag', 'report': report})
    except Exception:
        pass
    return report
