from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("API")
ADMIN_ID = int(os.getenv("ADMIN_ID"))


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salem!\nXabarinizdi jazin, ol adminge jiberiledi"
    )

async def forward_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text

    msg = f"""
📩 Jana Xabar

👤 At: {user.full_name}
🆔 ID: {user.id}
📛 Username: @{user.username if user.username else "joq"}

💬 Xabar:
{text}
"""

    await context.bot.send_message(chat_id=ADMIN_ID, text=msg)
    await update.message.reply_text("Xabariniz jiberildi ✅ .")

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_message))

app.run_polling()