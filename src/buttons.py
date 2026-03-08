"""按鈕創建模塊"""
import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from bot.config import Config
from skills.scan import SkillScanner


# 全局掃描器實例
_scanner = None


def get_scanner() -> SkillScanner:
    """獲取技能掃描器"""
    global _scanner
    if _scanner is None:
        # 優先掃描用戶目錄
        user_skills = os.path.expanduser("~/.openclaw/workspace-frontdesk/skills")
        if os.path.exists(user_skills):
            _scanner = SkillScanner(user_skills)
        else:
            _scanner = SkillScanner(Config.SKILLS_DIR)
    return _scanner


def refresh_scanner():
    """刷新掃描器"""
    global _scanner
    _scanner = None
    return get_scanner()


def create_skill_buttons(skills: list = None, buttons_per_row: int = None) -> list:
    """創建技能按鈕列表"""
    if skills is None:
        # 動態掃描技能
        scanner = get_scanner()
        skills = scanner.scan()
    
    if buttons_per_row is None:
        buttons_per_row = Config.BUTTONS_PER_ROW
    
    buttons = []
    row = []
    
    # 限制按鈑數量
    max_buttons = Config.MAX_BUTTONS
    skills = skills[:max_buttons]
    
    for i, skill in enumerate(skills):
        # 根據分類選擇 emoji
        emoji = get_category_emoji(skill.get("category", "other"))
        
        # 截斷名稱
        name = skill.get("name", skill.get("id", "Unknown"))
        if len(name) > 15:
            name = name[:12] + "..."
        
        row.append(InlineKeyboardButton(
            text=f"{emoji} {name}",
            callback_data=f"skill_{skill['id']}"
        ))
        
        # 每行按鈕數量
        if (i + 1) % buttons_per_row == 0:
            buttons.append(row)
            row = []
    
    # 處理最後一行
    if row:
        buttons.append(row)
    
    return buttons


def create_main_menu() -> InlineKeyboardMarkup:
    """創建主菜單"""
    keyboard = create_skill_buttons()
    
    # 添加底部按鈕
    keyboard.append([
        InlineKeyboardButton("🔄 更新", callback_data="refresh"),
        InlineKeyboardButton("❓ 幫助", callback_data="help"),
        InlineKeyboardButton("⚙️ 設置", callback_data="settings")
    ])
    
    return InlineKeyboardMarkup(keyboard)


def create_skill_detail_menu(skill_id: str) -> InlineKeyboardMarkup:
    """創建技能詳情菜單"""
    keyboard = [
        [
            InlineKeyboardButton("▶️ 執行", callback_data=f"run_{skill_id}"),
            InlineKeyboardButton("📋 詳情", callback_data=f"info_{skill_id}")
        ],
        [
            InlineKeyboardButton("⬅️ 返回", callback_data="back_main")
        ]
    ]
    
    return InlineKeyboardMarkup(keyboard)


def create_back_menu() -> InlineKeyboardMarkup:
    """創建返回菜單"""
    keyboard = [
        [InlineKeyboardButton("⬅️ 返回主菜單", callback_data="back_main")]
    ]
    
    return InlineKeyboardMarkup(keyboard)


def create_pagination_menu(page: int, total_pages: int) -> InlineKeyboardMarkup:
    """創建分頁菜單"""
    keyboard = []
    row = []
    
    if page > 1:
        row.append(InlineKeyboardButton("◀️ 上一頁", callback_data=f"page_{page - 1}"))
    
    row.append(InlineKeyboardButton(f"📄 {page}/{total_pages}", callback_data="page_info"))
    
    if page < total_pages:
        row.append(InlineKeyboardButton("下一頁 ▶️", callback_data=f"page_{page + 1}"))
    
    keyboard.append(row)
    keyboard.append([InlineKeyboardButton("⬅️ 返回主菜單", callback_data="back_main")])
    
    return InlineKeyboardMarkup(keyboard)


def get_category_emoji(category: str) -> str:
    """獲取分類的 emoji"""
    emoji_map = {
        "image": "🎨",
        "translate": "📝",
        "social": "📱",
        "productivity": "⚡",
        "automation": "🤖",
        "media": "🎬",
        "music": "🎵",
        "weather": "📰",
        "writing": "✍️",
        "code": "💻",
        "data": "📊",
        "communication": "💬",
        "security": "🔒",
        "other": "📦"
    }
    return emoji_map.get(category.lower(), "📦")
