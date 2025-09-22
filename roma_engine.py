# roma_engine.py - simple ROMA-style planner 
# It decides the structure / substeps to include in the prompt sent to Dobby.
from crypto_engine import get_price
from utils import extract_symbol

def detect_intent(text: str) -> str:
    t = text.lower()
    if any(k in t for k in ["price", "btc", "eth", "coin", "token"]):
        return "crypto_price"
    if any(k in t for k in ["what is", "who is", "define", "explain", "meaning of"]):
        return "explain_concept"
    if any(k in t for k in ["stressed", "anxious", "panic", "calm", "help me", "i'm stressed"]):
        return "mindfulness_help"
    return "general_chat"

def build_context(user_text: str) -> dict:
    t = detect_intent(user_text)
    ctx = {"intent": t, "substeps": [], "wiki": "", "price": None}

    if t == "crypto_price":
        # find a symbol
        symbol = extract_symbol(user_text)
        ctx["price"] = get_price(symbol)
        ctx["substeps"] = [
            "Report current USD price and 24h change",
            "Explain what the price means in plain words (liquidity, volatility)",
            "Give a brief risk note and a calm practical step"
        ]
    elif t == "explain_concept":
        # In this simple version we don't call external wiki to keep code minimal,
        # but we instruct Dobby to give definition, history, modern relevance, and takeaway.
        ctx["substeps"] = [
            "Define the concept briefly",
            "Give historical or background context",
            "Explain core principles simply",
            "Give modern relevance and a short takeaway"
        ]
    elif t == "mindfulness_help":
        ctx["substeps"] = [
            "Acknowledge feelings in a calm tone",
            "Offer 1-2 short grounding exercises (breathing/labeling)",
            "Provide 2 practical reframing steps",
            "End with a warm encouraging takeaway"
        ]
    else:
        ctx["substeps"] = [
            "Understand the question",
            "Break it into small, answerable parts",
            "Answer each part clearly",
            "Provide one actionable next step"
        ]
    return ctx