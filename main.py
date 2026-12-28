
import os
import random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]

CHARS = "abcdefghijklmnopqrstuvwxyz0123456789"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 TikTok Username Generator\n"
        "استخدم /generate لاقتراح يوزرات رباعية."
    )

async def generate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    usernames = set()

    while len(usernames) < 20:
        usernames.add(
            "".join(random.choices(CHARS, k=4))
        )

    result = "\n".join("@" + u for u in sorted(usernames))

    await update.message.reply_text(
        "🎯 اقتراحات اليوزرات:\n\n" + result +
        "\n\n⚠️ هذه اقتراحات وليست نتائج تحقق من التوفر."
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("generate", generate))

app.run_polling()
