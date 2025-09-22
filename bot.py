# bot.py - Telegram bot glue
import os
import logging
import html
import time
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from utils import clean_text, safe_truncate
from roma_engine import build_context
from dobby_engine import call_dobby

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
KEEPALIVE_USER_ID = ( xxxxxxxxxx )  # User ID to send keep-alive messages to

def start(update, context):
    update.message.reply_text("Hi! I'm Mindful Mentor — a calm friend. Ask me about stress, philosophy, or a coin price (e.g. /price BTC).")

def help_cmd(update, context):
    update.message.reply_text("Send a message like 'I'm stressed about trades' or '/price BTC'.")

def price_cmd(update, context):
    args = context.args
    if not args:
        update.message.reply_text('Usage: /price BTC')
        return
    symbol = args[0]
    user_text = f'price {symbol}'
    ctx = build_context(user_text)
    reply = call_dobby(user_text, ctx)
    # Telegram HTML-safe
    for chunk in safe_truncate(reply):
        update.message.reply_text(chunk, parse_mode='HTML')

def message_handler(update, context):
    text = clean_text(update.message.text or '')
    if not text:
        return
    ctx = build_context(text)
    update.message.reply_text('Thinking... I will reply like a calm teacher.')
    reply = call_dobby(text, ctx)
    for chunk in safe_truncate(reply):
        update.message.reply_text(chunk, parse_mode='HTML')

def send_keepalive_message(context):
    """Send a keep-alive message every 5 minutes to keep bot active"""
    try:
        bot = context.bot
        message = "🤖 Bot is active and running! Everything looks good."
        bot.send_message(chat_id=KEEPALIVE_USER_ID, text=message)
        logger.info(f"Keep-alive message sent to user {KEEPALIVE_USER_ID}")
    except Exception as e:
        logger.error(f"Failed to send keep-alive message: {e}")

def main():
    if not TOKEN:
        raise RuntimeError('Set TELEGRAM_BOT_TOKEN environment variable.')
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    jq = updater.job_queue
    
    # Add command and message handlers
    dp.add_handler(CommandHandler('start', start))
    dp.add_handler(CommandHandler('help', help_cmd))
    dp.add_handler(CommandHandler('price', price_cmd, pass_args=True))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, message_handler))
    
    # Schedule keep-alive messages every 5 minutes (300 seconds)
    jq.run_repeating(send_keepalive_message, interval=300, first=300)
    logger.info(f"Scheduled keep-alive messages every 5 minutes to user {KEEPALIVE_USER_ID}")
    
    print('Bot started with keep-alive messages. Press Ctrl+C to stop.')
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()