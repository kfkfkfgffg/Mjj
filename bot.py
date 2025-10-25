import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackContext

logging.basicConfig(level=logging.INFO)
BOT_TOKEN = "8405070832:AAGMjKz59NAJI9xtk1OJFOOSNW-JVh1Z6dQ"

async def start(update: Update, context: CallbackContext) -> None:
    user = update.effective_user
    welcome_text = f"""Привет {user.first_name}! Добро пожаловать в бота 1XBET!

🎰 Лучшие азартные игры
⚽ Ставки на спорт  
🎁 Бонусы для новых игроков

Поддержка: @FASOPYT"""

    keyboard = [
        [InlineKeyboardButton("🎰 Открыть 1XBET", web_app={"url": "https://1xbet.xyz"})],
        [InlineKeyboardButton("📱 Скачать приложение", url="https://t.me/BUKMEKER_TOP_BONUS")],
        [InlineKeyboardButton("💬 Поддержка", url="https://t.me/FASOPYT")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)

def main():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    print("🚀 Бот 1XBET запущен!")
    application.run_polling()

if __name__ == '__main__':
    main()