from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import os

TOKEN = os.getenv("BOT_TOKEN")

WELCOME = """
🇯🇵 ဂျပန်ပြည်တွင်း အလုပ်အကိုင် ဝန်ဆောင်မှုမှ ကြိုဆိုပါသည်။

📌 Form ဖြည့်ပါ👇
https://docs.google.com/forms/d/e/1FAIpQLSfBIT3gRqH5NIsWnquqPB0zxk3Rc834EDTgD5KEiT5VW-bXew/viewform?usp=header

📩 Form ဖြည့်ပြီးပါက DONE လို့ ရေးပေးပါ။
"""

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for user in update.message.new_chat_members:
        await update.message.reply_text(
            f"မင်္ဂလာပါ {user.first_name} 👋\n\n{WELCOME}"
        )

app = Application.builder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome)
)

app.run_polling()
