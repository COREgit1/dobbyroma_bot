# dobby_engine.py - talks to Sentient / Fireworks (Dobby model)
import requests
from config import SENTIENT_API_KEY, SENTIENT_API_URL

def compose_messages(user_text: str, context: dict) -> list:
    system = (
        "You are Dobby, a calm and friendly human-like teacher and friend. "
        "Always explain WHY each step is taken. Be short, warm, and encouraging. "
        "Use the ROMA substeps the user provided. "
        "Output sections labeled: IDENTIFY:, BREAKDOWN:, RESPONSE:, TAKEAWAY:."
    )

    user = f"User message:\n{user_text}\n\n"
    if context.get('price'):
        p = context['price']
        user += f"Price data: {p.get('symbol')} = ${p.get('usd')}, 24h change {p.get('change_24h')}%\n\n"
    user += "Follow these substeps in your response:\n"
    for i, s in enumerate(context.get('substeps', []), 1):
        user += f"{i}. {s}\n"
    user += "\nKeep replies friendly and short (3-6 sentences per section)."

    return [{"role":"system","content":system},{"role":"user","content":user}]

def call_dobby(user_text: str, context: dict, temperature: float = 0.5, max_tokens: int = 600) -> str:
    messages = compose_messages(user_text, context)
    headers = {
        "Authorization": f"Bearer {SENTIENT_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "accounts/fireworks/models/llama-v3p1-70b-instruct",
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens
    }
    try:
        r = requests.post(SENTIENT_API_URL, headers=headers, json=payload, timeout=25)
        r.raise_for_status()
        j = r.json()
        return j.get('choices', [])[0].get('message', {}).get('content', 'No content')
    except Exception as e:
        return f"Error contacting Dobby: {e}"