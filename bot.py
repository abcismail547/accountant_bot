from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
import config
import bot_handlers


def main():
    """Start the bot"""
    # Create application
    application = Application.builder().token(config.TELEGRAM_TOKEN).build()
    
    # Add command handlers
    application.add_handler(CommandHandler("start", bot_handlers.start_command))
    application.add_handler(CommandHandler("thismonth", bot_handlers.thismonth_command))
    application.add_handler(CommandHandler("month", bot_handlers.month_command))
    application.add_handler(CommandHandler("date", bot_handlers.date_command))
    
    # Add message handlers
    application.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND, 
        bot_handlers.handle_message
    ))
    application.add_handler(MessageHandler(filters.PHOTO, bot_handlers.handle_photo))
    
    # Start bot
    print("Bot is running...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
