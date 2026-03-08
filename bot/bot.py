"""Bot 核心設置"""
import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CallbackContext
from bot.config import Config
from src.buttons import create_skill_buttons, create_main_menu
from src.skills import handle_skill_callback


def setup_bot(application: Application):
    """設置 Bot 處理器"""
    # 設置日誌
    logging.basicConfig(
        level=getattr(logging, Config.LOG_LEVEL),
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    
    # 處理器
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(handle_skill_callback))
    
    print("✅ Bot 處理器設置完成")


def start(update: Update, context: CallbackContext):
    """處理 /start 命令"""
    user = update.effective_user
    
    # 發送歡迎消息
    update.message.reply_text(
        text=f"🤖 歡迎 {user.first_name if user.first_name else user.username}！\n\n"
             f"我是一個技能選擇器機器人。\n\n"
             f"點擊下方按鈕選擇技能：",
        reply_markup=create_main_menu()
    )


def help_command(update: Update, context: CallbackContext):
    """處理 /help 命令"""
    help_text = """
🤖 SkillSelectorBot 幫助

我是一個技能選擇器機器人，可以通過按鈕選擇和使用各種技能。

可用技能：

1. 🌐 網頁截圖 - 截取網頁截圖
2. 📝 翻譯 - 翻譯文本
3. 🎨 圖片生成 - 生成圖片
4. 🔍 搜尋 - 網路搜尋
5. 📰 天氣 - 查詢天氣
6. 💾 備份 - 資料備份

使用方法：
- 點擊 /start 開始
- 選擇技能按鈕
- 按照提示操作

有問題請聯繫管理員。
"""
    update.message.reply_text(help_text)
