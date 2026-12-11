
import os
import asyncio
import logging

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# Bot tokenını Render Environment Variables bölümünden alır.
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hele gardaş! ŞERİFCAN geldi! 😎\n"
        "N'aber, nasılsın? Benimle muhabbet etmeye başlayabilirsin."
    )


async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    msg = update.message.text.lower()

    if "selam" in msg or "merhaba" in msg:
        answer = "Hele hoş geldin gardaş! N'eysen, keyifler nasıl?"
    elif "nasılsın" in msg:
        answer = "İyiyik gardaş, sen nasılsın? Allah keyfini bozmasın!"
    elif "ne yapıyorsun" in msg:
        answer = "Burda oturmuş gardaşlarla muhabbet ediyik. Sen ne ediyin?"
    elif "adın ne" in msg:
        answer = "Benim adım ŞERİFCAN! Antep'in dijital gardaşıyım. 😎"
    elif "gaziantep" in msg or "antep" in msg:
        answer = "Ula Antep deyince akan sular durur gardaş! ❤️"
    elif "teşekkür" in msg or "sağ ol" in msg:
        answer = "Eyvallah gardaş, başım gözüm üstüne!"
    else:
        answer = "Hele anlat gardaş, seni dinliyik. 😎"

    await update.message.reply_text(answer)


def main():
    if not TOKEN:
        raise RuntimeError(
            "TELEGRAM_BOT_TOKEN bulunamadı! "
            "Render Environment Variables bölümüne ekle."
        )

    # Event loop hatasına karşı
    asyncio.set_event_loop(asyncio.new_event_loop())

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, reply)
    )

    print("ŞERİFCAN çalışmaya başladı!")
    app.run_polling()


if __name__ == "__main__":
    main()
