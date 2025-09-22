# config.py
# Put your tokens here or set them as environment variables and read from os.getenv.
import os

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")  # Telegram bot token
SENTIENT_API_KEY = os.getenv("SENTIENT_API_KEY")      # Sentient / Fireworks API key
SENTIENT_API_URL = "https://api.fireworks.ai/inference/v1/chat/completions"
COINGECKO_API = "https://api.coingecko.com/api/v3"