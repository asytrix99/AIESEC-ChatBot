from typing import Final
from telegram import Update, BotCommand
from telegram.ext import Application, CommandHandler, ContextTypes
import oGV
import oGTA

# Read bot token from file
with open('token.txt', 'r') as f:
    TOKEN: Final[str] = f.read().strip()

# --- Command Handlers ---


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Hello! Welcome to AIESEC in NUS Bot!")


async def help(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        """
The following commands are available:
/start   -> Welcome Message
/help    -> This Message
/content -> Information about AIESEC in NUS Bot
/contact -> Information about Contacting Developers
        """
    )


async def content(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send information about AIESEC in NUS Bot."""
    await update.message.reply_text(
        "We can help you to match your preferences in oGV or oGTA programs to your needs!\n"
        "\n"
        "You can choose your preferred experience (oGV or oGTA)\n"
        "/ogv - Outgoing Global Volunteer opportunities\n"
        "/ogta - Outgoing Global Talent opportunities\n"
    )


async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "You can contact the developers here @bingchilling or @fookang on Telegram."
    )


# --- Register Commands with Telegram (so they appear in / menu) ---
async def post_init(application: Application) -> None:
    commands = [
        BotCommand("start", "Welcome Message"),
        BotCommand("help", "Show help message"),
        BotCommand("content", "Info about AIESEC in NUS Bot"),
        BotCommand("contact", "Contact developers"),
        BotCommand("ogv", "Outgoing Global Volunteer opportunities"),
        BotCommand("ogv_europe", "Europe opportunities"),
        BotCommand("ogv_asia", "Asia opportunities"),
        BotCommand("ogta", "Outgoing Global Talent opportunities"),
        BotCommand("ogta_europe", "Europe opportunities"),
        BotCommand("ogta_asia", "Asia opportunities"),
    ]
    await application.bot.set_my_commands(commands)


if __name__ == '__main__':
    print("Bot started...")
    application = Application.builder().token(TOKEN).post_init(post_init).build()

    # Register command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help))
    application.add_handler(CommandHandler("content", content))
    application.add_handler(CommandHandler("contact", contact))
    application.add_handler(CommandHandler("ogv", oGV.oGV))
    application.add_handler(CommandHandler("ogv_europe", oGV.ogv_europe))
    application.add_handler(CommandHandler("ogv_asia", oGV.ogv_asia))
    application.add_handler(CommandHandler("ogta", oGTA.oGTA))
    application.add_handler(CommandHandler("ogta_europe", oGTA.ogta_europe))
    application.add_handler(CommandHandler("ogta_asia", oGTA.ogta_asia))

    # Run the bot
    print("Bot is running...")
    application.run_polling(poll_interval=3)
