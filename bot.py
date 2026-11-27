import os
import telebot

TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is not configured")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "Welcome to DAVIT SOLUTIONS! 🚀\n\n"
        "Smart Telegram Bots & Business Automation.\n\n"
        "Choose an option:\n"
        "/shop - Online Store\n"
        "/help - Help"
    )

@bot.message_handler(commands=["shop"])
def shop(message):
    bot.reply_to(
        message,
        "🛍 Welcome to our Online Store!\n"
        "Our product catalog is coming soon."
    )

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(
        message,
        "Contact DAVIT SOLUTIONS for assistance."
    )

bot.infinity_polling()
