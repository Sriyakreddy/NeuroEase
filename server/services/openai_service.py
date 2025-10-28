
import os
import asyncio
import openai
from typing import Optional

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

async def summarize_text(text: str) -> str:
    """
    Calls OpenAI to produce a short summary. If OPENAI_API_KEY is not set, return a naive local summary.
    """
    if not OPENAI_API_KEY:
        # fallback naive summarization
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        short = ' '.join(sentences[:2])
        return (short + '...') if short else text[:200]

    prompt = f"Summarize the following text into 2-3 concise sentences, in plain accessible language suitable for neurodivergent readers:\n\n{text}\n\nSummary:"
    try:
        # Use ChatCompletion if available
        resp = openai.ChatCompletion.create(
            model='gpt-4',
            messages=[{'role':'system','content':'You are a helpful assistant that writes clear, concise, and accessible summaries.'},
                      {'role':'user','content':prompt}],
            max_tokens=200,
            temperature=0.2
        )
        summary = resp['choices'][0]['message']['content'].strip()
        return summary
    except Exception as e:
        # fallback
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        short = ' '.join(sentences[:2])
        return (short + '...') if short else text[:200]

async def rewrite_text(text: str, style: Optional[str]='professional') -> str:
    """
    Rewrites text according to a style prompt.
    """
    if not OPENAI_API_KEY:
        return f"[{style}] " + text
    style_map = {
        'professional': 'Rewrite the following text in a concise, professional and neutral tone. Keep it suitable for workplace communication.',
        'friendly': 'Rewrite the following text in a friendly, informal tone.',
        'concise': 'Rewrite to be as concise as possible while keeping meaning.',
        'simple': 'Rewrite the text using simple words and short sentences for increased readability.'
    }
    instruction = style_map.get(style, style_map['professional'])
    prompt = instruction + "\n\nOriginal:\n" + text + "\n\nRewritten:"
    try:
        resp = openai.ChatCompletion.create(
            model='gpt-4',
            messages=[{'role':'system','content':'You are an expert writing assistant.'},
                      {'role':'user','content':prompt}],
            max_tokens=300,
            temperature=0.3
        )
        out = resp['choices'][0]['message']['content'].strip()
        return out
    except Exception as e:
        return f"[{style}] " + text
