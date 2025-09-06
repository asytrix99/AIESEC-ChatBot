from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Command handler for /oGV

async def oGV(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle Outgoing Global Volunteer selection and ask for region."""
    await update.message.reply_text(
        "Great choice! You selected Outgoing Global Volunteer (oGV) opportunities.\n\n"
        "Which region do you prefer? Please choose one:\n"
        "/ogv_europe - Europe\n"
        "/ogv_asia - Asia\n"
    )


async def ogv_europe(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("You selected Europe! We have many opportunities in countries like Greece, Azerbaijan, and Romania.")


async def ogv_asia(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("You selected Asia! Explore programs in countries like Korea, Cambodia, and Vietnam.")
