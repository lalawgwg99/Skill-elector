"""Telegram Bot 入口文件"""
import os
from dotenv import load_dotenv
from telegram.ext import Application, CommandHandler, CallbackQueryHandler
from bot.bot import setup_bot
from bot.config import Config

load_dotenv()

def main():
    """啟動 Bot"""
    # 獲取 Bot Token
    token = os.getenv("TELEGRAM_BOT_TOKEN", Config.BOT_TOKEN)
    
    # 創建 Application
    application = Application.builder().token(token).build()
    
    # 設置 Bot
    setup_bot(application)
    
    # 啟動 Bot
    print(f"🤖 Bot 啟動中...")
    application.run_polling(allowed_updates=['message', 'callback_query'])

if __name__ == "__main__":
    main()
