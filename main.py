import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Setup logging system to catch errors
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Response when a user types /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('Hello buddy! I am your chatbot. How can I help you today?')

# Echo back the user's message
async def reply_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_text = update.message.text
    await update.message.reply_text(f'You said: {user_text}')

def main():
    # Replace this with your actual Bot Token from BotFather
    TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
    
    # Create the application
    application = Application.builder().token(TOKEN).build()

    # Add handlers for commands and messages
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_message))

    # Start the bot
    print("Bot is running successfully...")
    application.run_polling()

if __name__ == '__main__':
    main()
