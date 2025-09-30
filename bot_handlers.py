from datetime import datetime
from telegram import Update
from telegram.ext import ContextTypes
import expense_parser
import sheets_handler
import receipt_processor


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    welcome_message = """
Welcome to Expense Tracker Bot! 💰

I can help you track your daily expenses. Here's how to use me:

📝 To add an expense:
- Send a message like: "dinner 150 taka at local restaurant"
- Or: "bought groceries 500 tk"
- Or: Send a photo of your receipt 📸

📊 To view expenses:
- /thismonth - View this month's expenses
- /month 2024 09 - View specific month
- /date 2024-09-30 - View specific date

Let's start tracking your expenses! 🚀
    """
    await update.message.reply_text(welcome_message)


async def thismonth_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /thismonth command"""
    now = datetime.now()
    expenses = sheets_handler.get_monthly_expenses(now.year, now.month)
    
    if not expenses:
        await update.message.reply_text(f"No expenses recorded for {now.strftime('%B %Y')} 📭")
        return
    
    total = sum(exp['amount'] for exp in expenses)
    
    message = f"📊 Expenses for {now.strftime('%B %Y')}:\n\n"
    for exp in expenses:
        message += f"• {exp['date']} - ৳{exp['amount']:.2f}\n"
        message += f"  {exp['description']} at {exp['place']}\n\n"
    
    message += f"💰 Total: ৳{total:.2f}"
    
    await update.message.reply_text(message)


async def month_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /month command"""
    if len(context.args) != 2:
        await update.message.reply_text("Usage: /month YYYY MM\nExample: /month 2024 09")
        return
    
    try:
        year = int(context.args[0])
        month = int(context.args[1])
        
        expenses = sheets_handler.get_monthly_expenses(year, month)
        
        if not expenses:
            month_name = datetime(year, month, 1).strftime('%B %Y')
            await update.message.reply_text(f"No expenses recorded for {month_name} 📭")
            return
        
        total = sum(exp['amount'] for exp in expenses)
        month_name = datetime(year, month, 1).strftime('%B %Y')
        
        message = f"📊 Expenses for {month_name}:\n\n"
        for exp in expenses:
            message += f"• {exp['date']} - ৳{exp['amount']:.2f}\n"
            message += f"  {exp['description']} at {exp['place']}\n\n"
        
        message += f"💰 Total: ৳{total:.2f}"
        
        await update.message.reply_text(message)
    except ValueError:
        await update.message.reply_text("Invalid date format. Use: /month YYYY MM")


async def date_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /date command"""
    if len(context.args) != 1:
        await update.message.reply_text("Usage: /date YYYY-MM-DD\nExample: /date 2024-09-30")
        return
    
    date_str = context.args[0]
    expenses = sheets_handler.get_expenses_by_date(date_str)
    
    if not expenses:
        await update.message.reply_text(f"No expenses recorded for {date_str} 📭")
        return
    
    total = sum(exp['amount'] for exp in expenses)
    
    message = f"📊 Expenses for {date_str}:\n\n"
    for exp in expenses:
        message += f"• ৳{exp['amount']:.2f} - {exp['description']}\n"
        message += f"  at {exp['place']} ({exp['time']})\n\n"
    
    message += f"💰 Total: ৳{total:.2f}"
    
    await update.message.reply_text(message)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text messages containing expense information"""
    text = update.message.text
    
    # Parse the expense
    expense_data = expense_parser.parse_expense(text)
    
    if not expense_data:
        await update.message.reply_text(
            "Sorry, I couldn't understand that expense. Please try again.\n"
            "Example: 'dinner 150 taka at local restaurant'"
        )
        return
    
    # Save to Google Sheet
    success = sheets_handler.save_to_sheet(expense_data)
    
    if success:
        message = f"✅ Expense saved successfully!\n\n"
        message += f"💰 Amount: ৳{expense_data['amount']:.2f}\n"
        message += f"📝 Description: {expense_data['description']}\n"
        message += f"📍 Place: {expense_data['place']}\n"
        message += f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        
        await update.message.reply_text(message)
    else:
        await update.message.reply_text("❌ Failed to save expense. Please try again.")


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle receipt photos"""
    try:
        # Send processing message
        processing_msg = await update.message.reply_text("📸 Processing receipt image... Please wait.")
        
        # Get the photo (highest resolution)
        photo = update.message.photo[-1]
        
        # Download photo
        file = await context.bot.get_file(photo.file_id)
        photo_bytes = await file.download_as_bytearray()
        
        # Process receipt
        receipt_data = receipt_processor.process_receipt_image(bytes(photo_bytes))
        
        if not receipt_data:
            await processing_msg.edit_text(
                "❌ Could not process the receipt image.\n\n"
                "Please make sure:\n"
                "• The image is clear and well-lit\n"
                "• The receipt is fully visible\n"
                "• Text is readable\n\n"
                "Or you can send the expense details as text instead."
            )
            return
        
        # Validate receipt data
        if not receipt_processor.validate_receipt_data(receipt_data):
            await processing_msg.edit_text(
                "❌ Could not extract valid information from the receipt.\n"
                "Please send expense details as text."
            )
            return
        
        # Prepare expense data for saving
        expense_data = {
            'amount': receipt_data['amount'],
            'description': receipt_data['description'],
            'place': receipt_data['place']
        }
        
        # Save to Google Sheet
        success = sheets_handler.save_to_sheet(expense_data)
        
        if success:
            # Format and send summary
            summary = receipt_processor.format_receipt_summary(receipt_data)
            summary += f"\n📅 Saved at: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
            summary += "\n✅ Expense saved to your sheet!"
            
            await processing_msg.edit_text(summary)
        else:
            await processing_msg.edit_text(
                "❌ Receipt processed but failed to save to Google Sheets.\n"
                "Please try again or send expense details as text."
            )
            
    except Exception as e:
        print(f"Error handling photo: {e}")
        await update.message.reply_text(
            "❌ An error occurred while processing the receipt.\n"
            "Please try again or send expense details as text."
        )