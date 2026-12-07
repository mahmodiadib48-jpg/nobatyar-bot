import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler

# توکن به صورت خودکار از تنظیمات Render خوانده می‌شود
BOT_TOKEN = os.environ.get("BOT_TOKEN")
DOCTOR_URL = "https://rayteb.tamin.ir/Doctor/00056834"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [InlineKeyboardButton("📅 رزرو نوبت", url=DOCTOR_URL)],
        [InlineKeyboardButton("🕒 ساعت کاری", callback_data='hours')],
        [InlineKeyboardButton("📍 آدرس و تماس", callback_data='contact')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("سلام 👋\nبه ربات نوبت‌دهی خوش آمدید:", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    if query.data == 'hours':
        await query.edit_message_text(text="ساعت کاری: (اینجا ساعت رو بنویس)")
    elif query.data == 'contact':
        await query.edit_message_text(text="آدرس: سنندج\nتماس: (اینجا شماره رو بنویس)")

if __name__ == '__main__':
    application = ApplicationBuilder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    application.run_polling()
