from telegram import Update
from telegram.ext import ContextTypes

# Command handler for /oGTA


async def oGTA(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle Global Talent selection and ask for region."""
    await update.message.reply_text(
        "Great choice! You selected Outgoing Global Talent (oGTA) opportunities.\n\n"
        "Which region do you prefer? Please choose one:\n"
        "/ogta_europe - Europe\n"
        "/ogta_asia - Asia\n"
    )


async def ogta_europe(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("You selected Europe! We have many opportunities in countries like Greece, Azerbaijan, and Romania.")


async def ogta_asia(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("You selected Asia! Explore programs in countries like Korea, Cambodia, and Vietnam.")
