from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler

# توکن ربات (داخل کد قرار گرفته است)
BOT_TOKEN = "9121324768:AAGUgcJe573x5a1Kve04awQBdCVcQ8DKjZA"
DOCTOR_URL = "https://rayteb.tamin.ir/Doctor/00072166"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [InlineKeyboardButton("📅 رزرو نوبت دکتر میراحمدی", url=DOCTOR_URL)],
        [InlineKeyboardButton("🕒 ساعت کاری و زمان باز شدن نوبت‌ها", callback_data="hours")],
        [InlineKeyboardButton("📍 آدرس و تماس", callback_data="contact")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("سلام 👋\nبه ربات نوبت‌دهی دکتر توفیق میراحمدی (جراح عمومی) خوش آمدید:", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    if query.data == "hours":
        await query.edit_message_text(text="⏰ نکته بسیار مهم:\nنوبت‌های دکتر میراحمدی در سامانه تامین اجتماعی، هر روز رأس ساعت ۱۴:۰۰ (۲ بعدازظهر) برای روز بعد باز می‌شود.\nبرای رزرو موفق، دقیقاً در این ساعت وارد سامانه شوید.")
    elif query.data == "contact":
        await query.edit_message_text(text="📍 آدرس: کردستان، سنندج، پلی‌کلینیک سنندج\n📞 شماره تماس: 123456789 (لطفاً شماره واقعی را جایگزین کنید)")

if __name__ == "__main__":
    application = ApplicationBuilder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    application.run_polling()
