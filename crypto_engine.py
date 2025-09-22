# crypto_engine.py - uses CoinGecko public API to fetch prices
import requests
from config import COINGECKO_API

# small quick mapping for common tickers to CoinGecko ids
QUICK_MAP = {
    "BTC": "bitcoin", "ETH": "ethereum", "USDT": "tether", "USDC": "usd-coin",
    "BNB": "binancecoin", "ADA": "cardano", "SOL": "solana", "DOGE": "dogecoin",
    "MATIC": "matic-network", "LTC": "litecoin"
}

def lookup_coin_id(symbol: str):
    if not symbol:
        return None
    s = symbol.upper()
    if s in QUICK_MAP:
        return QUICK_MAP[s]
    # fallback: use search endpoint
    try:
        r = requests.get(f"{COINGECKO_API}/search", params={"query": symbol}, timeout=6)
        r.raise_for_status()
        j = r.json()
        coins = j.get('coins') or []
        if coins:
            return coins[0].get('id')
    except Exception:
        return None
    return None

def get_price(symbol: str):
    cid = lookup_coin_id(symbol)
    if not cid:
        return None
    try:
        r = requests.get(f"{COINGECKO_API}/simple/price",
                         params={"ids": cid, "vs_currencies": "usd", "include_24hr_change": "true"},
                         timeout=6)
        r.raise_for_status()
        j = r.json()
        entry = j.get(cid)
        if not entry:
            return None
        return {
            "id": cid,
            "symbol": symbol.upper(),
            "usd": entry.get("usd"),
            "change_24h": entry.get("usd_24h_change")
        }
    except Exception:
        return None