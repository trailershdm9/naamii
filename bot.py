import os
from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    raise ValueError("⚠️ TELEGRAM_BOT_TOKEN is not set.")

def start(update: Update, context: CallbackContext):
    update.message.reply_text("👋 Hello! Bot is running on Render.")

def handle_message(update: Update, context: CallbackContext):
    movie_name = update.message.text
    fake_link = f"https://example.com/download/{movie_name.replace(' ', '_')}"
    update.message.reply_text(f"🎬 You searched for: {movie_name}\n🔗 Link: {fake_link}")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))
    print("✅ Bot started...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
