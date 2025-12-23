import utils.clients
import utils.http_session
import utils.transport
import utils.session
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

BOT_TOKEN = "8150757687:AAG_JdUTyRNeyZKCqoVWmTDA16ri5bzhdQw"

# ---------------- /start ----------------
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

# ---------------- Buttons ----------------
async def handle_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    responses = {
        "EMAIL": "📧 Email:\nobedojingwa@gmail.com",
        "GITHUB": "💻 GitHub:\nhttps://github.com/Obed-Ojingwa",
        "LINKEDIN": "🔗 LinkedIn:\nhttps://www.linkedin.com/in/obed-ojingwa-94a73422a/",
        "WHATSAPP": "📱 WhatsApp:\n+234XXXXXXXXXX",
    }

    await query.message.reply_text(responses.get(query.data, "Invalid option"))

# ---------------- MAIN ----------------
async def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(handle_button))

    await app.initialize()
    await app.start()
    await app.bot.initialize()

    print("🚀 Portfolio Bot is running...")

    # Keep alive forever
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
