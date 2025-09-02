import csv
import requests

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler

async def stert(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["погода", "акции", "валюта"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text("привет: выберите действие: ", reply_markup =  reply_markup)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE);
    text = update.message.text.lower()
    if text == "поогда":
        await update.message.reply_text(get_woster())
    elif text  == "акции":
        await update.message.reply_text(get_stock_price())
    elif text  == "валюта ":
        await update.message.reply_text(get_btc_price())
    else:
        await update.message.reply_text('не понял комманду, выберите  из меню ')

def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN.build)
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()