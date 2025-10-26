from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes, CommandHandler
from typing import final
from telegram.constants import ParseMode

TOKEN: final = '8402404523:AAHbKqdWcN1mNzcgNbYl93zUp--nMCa5G2M'
BOT_USERNAME: final = '@dehkadeARG_bot'

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # This is an asynchronous function, so it needs to be awaited.
    with open(r'C:\Users\User1\Desktop\dehkadeh\ARG\ARG-2.jpg', 'rb') as fake_end:
        await update.message.reply_document(
            document=fake_end,
            caption='welcome mystery seeker'
        )

# 'https://dehkadebazi.com/api-shop/storage/site-pages/ARG-2-1757577438100.png'

# This function is now responsible for sending the replies directly.
# It is now defined as async because it calls an async function (reply_text).
async def handle_responses(update: Update, text: str):
    # Check for the '630' keyword in the text
    if '630' in text:
        # The text is now correctly formatted for HTML with the <b> tag for bolding.
        # This method is more robust and less prone to formatting errors.
        formatted_text = (
            'ایده اولیه دهکده بازی، <b><i>به</i></b> عنوان مجموعه‌ای که بسیا<b><i>ر</i></b> جدی به <b><i>با</i></b>زی‌ها بپردازد از سال 1398 در ذهن ما جرقه زد. ابتدا به سراغ طراحی بازی‌های مختلف رفتیم که اولین آن‌ها ترور بود و برای رفاه مخاطبان‌مان یک فروشگاه بوردگیم ساده نیز راه اندازی کردیم، سپس در <b><i>پ</i></b>ا<b><i>یا</i></b>ن پاند<b><i>م</i></b>ی کرونا شروع <b><i>ب</i></b>ه برگزاری رویداد کر<b><i>د</i></b>یم، شامل رویداد<b><i>ه</i></b>ای سازمانی، تفریحی و آموزشی که در نهایت این <b><i>رو</i></b>یداد ها اولین با<b><i>ز</i></b>ی محیطی خودمان را طراحی و اجرا کردیم.\n'
            'هم اکنون مجموعه دهکده <b><i>ب</i></b>ازی، فعالیت‌های متنوعی د<b><i>ر</i></b> حوزه بازی‌های رومیزی ا<b><i>ن</i></b>ج<b><i>ام</i></b> می‌د<b><i>ه</i></b>د. فروش ا<b><i>نو</i></b>اع باز<b><i>ی‌</i></b>ها، طراحی بازی‌های رومیزی و البته رویدادهای تفریحی و <b><i>س</i></b>از<b><i>م</i></b>انی همگی از جمله فعالیت‌های کنونی دهکده <b><i>با</i></b>زی هستند.\n'
            'ما اعتقاد دا<b><i>ر</i></b>یم طرفداران بازی‌های رومیزی، لایق بهترین خدمات و ام<b><i>ک</i></b>انات هستند.'
        )
        await update.message.reply_text(formatted_text, parse_mode=ParseMode.HTML)
        return  # Return to stop further processing in this function

    if 'روز برنامه نویس مبارک' in text:
        await update.message.reply_text('place holder final thank you')
        return

    # If no specific command is matched, send the default reply.
    await update.message.reply_text('متوجه نشدم')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message_type: str = update.message.chat.type
    text: str = update.message.text

    print(f'user: ({update.message.from_user.username}) in {message_type}: "{text}"')

    # This part of the logic handles group and private chats
    if message_type == 'group':
        if BOT_USERNAME in text:
            new_text: str = text.replace(BOT_USERNAME, '').strip()
            # Await the response handler because it's an async function.
            await handle_responses(update, new_text)
        else:
            return  # Exit if the bot is not mentioned in a group chat
    else:  # Private chat
        # Await the response handler here as well.
        await handle_responses(update, text)

async def error(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f'update {update} caused error {context.error}')

if __name__ == '__main__':
    print('starting...')
    app = Application.builder().token(TOKEN).build()

    # commands
    app.add_handler(CommandHandler('start', start_command))

    # messages
    # filters.TEXT is a correct filter for text messages
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    # error handling
    app.add_error_handler(error)

    print('polling...')
    app.run_polling(poll_interval=3)
