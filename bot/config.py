"""Bot 配置"""
import os


class Config:
    # Bot Token (從 BotFather 獲取)
    BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
    
    # 管理員 ID
    ADMIN_IDS = []
    
    # 技能配置 - 動態掃描
    SCAN_SKILLS = True
    SKILLS_DIR = os.path.expanduser("~/openclaw/skills")
    USER_SKILLS_DIR = os.path.expanduser("~/.openclaw/workspace-frontdesk/skills")
    
    # 按鈕配置
    BUTTONS_PER_ROW = 3  # 每行按鈕數量
    MAX_BUTTONS = 24     # 最多顯示按鈕數量
    
    # 日誌配置
    LOG_LEVEL = "INFO"
    LOG_FILE = "bot.log"
    
    # 其他配置
    HELP_TEXT = """
🤖 SkillSelectorBot 幫助

我是一個技能選擇器機器人，可以透過按鈕選擇和使用各種技能。

使用方法：
- 點擊 /start 開始
- 選擇技能按鈕
- 點擊「執行」運行技能
- 點擊「返回」回到主菜單

有問題請聯繫管理員。
"""
    SETTINGS_TEXT = """
⚙️ 設置

版本：v1.0.0
開發者：UUZero

功能：
- 動態技能掃描
- 按鈕界面
- 技能執行
- 使用統計

歡迎使用！
"""
