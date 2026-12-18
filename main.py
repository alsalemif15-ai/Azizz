import os
import logging
from telegram import Bot
from telegram.ext import Application

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = os.environ["CHANNEL_ID"]

logging.basicConfig(level=logging.INFO)

async def start(update, context):
    await update.message.reply_text(
        "أهلاً بك في بوت الوظائف العسكرية 🇸🇦"
    )

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await app.updater.idle()

if __name__ == "__main__":
    import asyncio
    from telegram.ext import CommandHandler
    asyncio.run(main())
