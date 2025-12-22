import asyncio
import sys
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

# -------------------------------------------------
# WINDOWS EVENT LOOP FIX (CRITICAL)
# -------------------------------------------------
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

# -------------------------------------------------
# CONFIG
# -------------------------------------------------
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

# -------------------------------------------------
# /start COMMAND
# -------------------------------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 *Hello, I’m Obed Ojengwa*\n\n"
        "I’m a *Software Engineer* with experience in:\n"
        "• Android Development (Kotlin, Jetpack Compose, MVVM)\n"
        "• Backend Development (FastAPI, Node.js)\n"
        "• Data Analysis (Python, SQL, Excel)\n"
        "• API Integration & Automation\n\n"
        "Use the buttons below to contact me 👇"
    )

    keyboard = [
        [
            InlineKeyboardButton("📧 Email", callback_data="EMAIL"),
            InlineKeyboardButton("💻 GitHub", callback_data="GITHUB"),
        ],
        [
            InlineKeyboardButton("🔗 LinkedIn", callback_data="LINKEDIN"),
            InlineKeyboardButton("📱 WhatsApp", callback_data="WHATSAPP"),
        ],
    ]

    await update.message.reply_text(
        text=text,
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# -------------------------------------------------
# CALLBACK HANDLER
# -------------------------------------------------
async def handle_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    responses = {
        "EMAIL": "📧 Email:\nobedojingwa@gmail.com",
        "GITHUB": "💻 GitHub:\nhttps://github.com/Obed-Ojingwa",
        "LINKEDIN": "🔗 LinkedIn:\nhttps://www.linkedin.com/in/obed-ojingwa-94a73422a/",
        "WHATSAPP": "📱 WhatsApp:\n+234XXXXXXXXXX",
    }

    await query.message.reply_text(
        responses.get(query.data, "Invalid option")
    )

# -------------------------------------------------
# MAIN ENTRY (NO ASYNCIO.RUN)
# -------------------------------------------------
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(handle_button))

    print("🚀 Portfolio Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
