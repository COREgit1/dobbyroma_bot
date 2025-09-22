# utils.py - small helper functions
import re

def clean_text(text: str) -> str:
    return text.strip()

def safe_truncate(text: str, limit: int = 4000) -> list:
    # Split long text into chunks safe for Telegram (approx 4000 chars)
    parts = []
    while text:
        parts.append(text[:limit])
        text = text[limit:]
    return parts

def extract_symbol(text: str) -> str:
    # Very simple symbol extractor: look for last token of uppercase letters/numbers
    tokens = re.findall(r"[A-Za-z0-9]{2,10}", text)
    if not tokens:
        return ""
    # prefer tokens that look uppercase like BTC, ETH
    for t in reversed(tokens):
        if t.isupper():
            return t
    return tokens[-1]