import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)



BOT_TOKEN = "8150757687:AAG_JdUTyRNeyZKCqoVWmTDA16ri5bzhdQw"

# ---------- /start (WELCOME) ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome!\n\nMy name is Obed C.\n\nClick the button below to view my portfolio.",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("📂 View Portfolio", callback_data="PORTFOLIO")]
        ])
    )

# ---------- Portfolio ----------
async def portfolio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    await query.message.reply_text(
        "*Obed Chukwunenye, Ojingwa*\n\n"
        "• Android Developer (Kotlin, Jetpack Compose, Java, XML)\n"
        "• Backend (FastAPI, Node.js, Python Programming)\n"
        "• Data Analysis (Python, SQL, Excel, Power BI)\n\n"
        "📧 EMAIL: obedojingwa@gmail.com\n"
        "📧 EMAIL: developer.obed@gmail.com\n"
        "WHATSAPP: https://wa.link/89mqxw \n"
        "💻 https://github.com/Obed-Ojingwa\n"
        "🔗 https://www.linkedin.com/in/obed-ojingwa-94a73422a/\n"
        "https://myportfolio-obed.netlify.app/",
        parse_mode="Markdown"
    )

# ---------- MAIN ----------
async def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(portfolio, pattern="^PORTFOLIO$"))

    await app.initialize()
    await app.updater.start_polling()   #  THIS WAS MISSING
    await app.start()

    print("🚀 Bot is running and listening for /start")

    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())





# 
# 
# 
# import asyncio
# from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
# from telegram.ext import (
#     ApplicationBuilder,
#     CommandHandler,
#     CallbackQueryHandler,
#     ContextTypes
# )

# BOT_TOKEN = "8150757687:AAG_JdUTyRNeyZKCqoVWmTDA16ri5bzhdQw"

# # ---------------- /start ----------------
# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     text = (
#         "👋 *Hello, I’m Obed Ojengwa*\n\n"
#         "I’m a *Software Engineer* with experience in:\n"
#         "• Android Development (Kotlin, Jetpack Compose, MVVM)\n"
#         "• Backend Development (FastAPI, Node.js)\n"
#         "• Data Analysis (Python, SQL, Excel)\n"
#         "• API Integration & Automation\n\n"
#         "Use the buttons below to contact me 👇"
#     )

#     keyboard = [
#         [
#             InlineKeyboardButton("📧 Email", callback_data="EMAIL"),
#             InlineKeyboardButton("💻 GitHub", callback_data="GITHUB"),
#         ],
#         [
#             InlineKeyboardButton("🔗 LinkedIn", callback_data="LINKEDIN"),
#             InlineKeyboardButton("📱 WhatsApp", callback_data="WHATSAPP"),
#         ],
#     ]

#     await update.message.reply_text(
#         text=text,
#         parse_mode="Markdown",
#         reply_markup=InlineKeyboardMarkup(keyboard)
#     )

# # ---------------- Buttons ----------------
# async def handle_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     query = update.callback_query
#     await query.answer()

#     responses = {
#         "EMAIL": "📧 Email:\nobedojingwa@gmail.com",
#         "GITHUB": "💻 GitHub:\nhttps://github.com/Obed-Ojingwa",
#         "LINKEDIN": "🔗 LinkedIn:\nhttps://www.linkedin.com/in/obed-ojingwa-94a73422a/",
#         "WHATSAPP": "📱 WhatsApp:\n+234XXXXXXXXXX",
#     }

#     await query.message.reply_text(
#         responses.get(query.data, "Invalid option")
#     )

# # ---------------- MAIN ----------------
# async def main():
#     app = ApplicationBuilder().token(BOT_TOKEN).build()

#     app.add_handler(CommandHandler("start", start))
#     app.add_handler(CallbackQueryHandler(handle_button))

#     # MANUAL LIFECYCLE (CRITICAL)
#     await app.initialize()
#     await app.start()
#     await app.bot.initialize()

#     print("🚀 Portfolio Bot is running...")

#     # Keep process alive forever
#     await asyncio.Event().wait()

# if __name__ == "__main__":
#     asyncio.run(main())

