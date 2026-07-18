from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Replace with your actual BotFather token
BOT_TOKEN = "YOUR_TELEGRAM_BOT_API_TOKEN"

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to the Echo Bot!\n\n"
        "Available commands:\n"
        "/start - Welcome message\n"
        "/help - List of commands\n"
        "/echo <message> - Echo back your message"
    )

# /help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 Commands:\n"
        "/start - Welcome message\n"
        "/help - List of commands\n"
        "/echo <message> - Echo back your message"
    )

# /echo command
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        message = " ".join(context.args)
        await update.message.reply_text(f"🔁 {message}")
    else:
        await update.message.reply_text("Usage: /echo <message>")

# Fallback for unknown messages
async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❓ Sorry, I didn’t understand that command. Try /help.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Register handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("echo", echo))
    app.add_handler(MessageHandler(filters.COMMAND, unknown))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()



# Brief Report
# Design Decisions
# Used python-telegram-bot for simplicity and reliability.

# Commands are kept minimal and clear to meet assignment requirements.

# Added a fallback handler for unknown commands to improve user experience.

# Challenges Faced
# Token Security: Ensuring the bot token is not exposed in public repositories. Solution: store token in environment variables.

# Deployment: Running locally is easy, but deploying to cloud requires handling persistent processes. Solution: use services like Heroku or Docker.

# Command Parsing: Handling /echo with arguments required splitting context.args.

# Testing
# Tested locally with python script.py.

# Verified responses for /start, /help, and /echo Hello World.

# Confirmed bot handles unknown commands gracefully.