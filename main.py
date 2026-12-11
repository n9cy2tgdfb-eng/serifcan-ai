
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hele gardaş, ŞERİFCAN geldi! 😎 Ne var ne yok, anlat bakalım."
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text.lower()

    if "selam" in msg or "merhaba" in msg:
        answer = "Hele hoş geldin gardaş! Nasılsın, keyifler nasıl?"
    elif "nasılsın" in msg:
        answer = "İyiyik gardaş, sen nasılsın? Allah muhabbetimizi artırsın!"
    elif "ne yapıyorsun" in msg:
        answer = "Burda oturmuş gardaşlarla muhabbet ediyik. Sen ne ediyin?"
    else:
        answer = "Hele anlat gardaş, seni dinliyik. 😎"

    await update.message.reply_text(answer)

def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN ayarlanmamış!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
    app.run_polling()

if __name__ == "__main__":
    main()
