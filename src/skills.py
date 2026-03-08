"""技能處理模塊"""
import logging
from telegram import Update
from telegram.ext import CallbackContext
from bot.config import Config
from src.buttons import (
    create_main_menu, 
    create_back_menu, 
    create_skill_detail_menu,
    get_scanner,
    refresh_scanner
)


logger = logging.getLogger(__name__)


def handle_skill_callback(update: Update, context: CallbackContext):
    """處理技能回調"""
    query = update.callback_query
    data = query.data
    
    # 確保回調回應
    query.answer()
    
    # 處理不同類型的回調
    if data == "back_main":
        query.edit_message_text(
            text="🤖 技能選擇器\n\n選擇一個技能開始使用：",
            reply_markup=create_main_menu()
        )
    elif data == "refresh":
        # 刷新技能列表
        refresh_scanner()
        scanner = get_scanner()
        skills = scanner.scan()
        query.edit_message_text(
            text=f"🔄 技能列表已更新！\n\n共找到 {len(skills)} 個技能\n\n選擇一個技能開始使用：",
            reply_markup=create_main_menu()
        )
    elif data == "help":
        query.edit_message_text(
            text=Config.HELP_TEXT,
            reply_markup=create_back_menu()
        )
    elif data == "settings":
        query.edit_message_text(
            text=Config.SETTINGS_TEXT,
            reply_markup=create_back_menu()
        )
    elif data.startswith("skill_"):
        skill_id = data.replace("skill_", "")
        show_skill_detail(query, skill_id)
    elif data.startswith("run_"):
        skill_id = data.replace("run_", "")
        run_skill(query, skill_id)
    elif data.startswith("info_"):
        skill_id = data.replace("info_", "")
        show_skill_info(query, skill_id)
    elif data.startswith("page_"):
        page = int(data.replace("page_", ""))
        show_page(query, page)


def show_skill_detail(query, skill_id: str):
    """顯示技能詳情"""
    scanner = get_scanner()
    skills = scanner.scan()
    
    # 查找技能
    skill = None
    for s in skills:
        if s["id"] == skill_id:
            skill = s
            break
    
    if not skill:
        query.edit_message_text(
            text="❌ 技能不存在",
            reply_markup=create_back_menu()
        )
        return
    
    text = f"""
🎯 技能：{skill.get('name', skill_id)}

描述：{skill.get('description', '無描述')}

路徑：{skill.get('path', 'Unknown')}

請選擇操作：
"""
    
    query.edit_message_text(
        text=text,
        reply_markup=create_skill_detail_menu(skill_id)
    )


def run_skill(query, skill_id: str):
    """執行技能"""
    scanner = get_scanner()
    skills = scanner.scan()
    
    skill = None
    for s in skills:
        if s["id"] == skill_id:
            skill = s
            break
    
    if not skill:
        query.edit_message_text(
            text="❌ 技能不存在",
            reply_markup=create_back_menu()
        )
        return
    
    # 這裡可以添加實際的技能執行邏輯
    # 目前顯示執行信息
    query.edit_message_text(
        text=f"⏳ 正在執行技能：{skill.get('name', skill_id)}...\n\n"
             f"📝 描述：{skill.get('description', '無描述')}\n\n"
             f"⚠️ 注意：此功能需要 OpenClaw 環境支持\n\n"
             f"點擊「詳情」查看更多信息",
        reply_markup=create_skill_detail_menu(skill_id)
    )
    
    logger.info(f"執行技能: {skill.get('name', skill_id)} (ID: {skill_id})")


def show_skill_info(query, skill_id: str):
    """顯示技能信息"""
    scanner = get_scanner()
    skills = scanner.scan()
    
    skill = None
    for s in skills:
        if s["id"] == skill_id:
            skill = s
            break
    
    if not skill:
        query.edit_message_text(
            text="❌ 技能不存在",
            reply_markup=create_back_menu()
        )
        return
    
    text = f"""
📋 技能信息

ID：{skill['id']}
名稱：{skill.get('name', 'Unknown')}
分類：{skill.get('category', 'other')}
描述：{skill.get('description', '無描述')}

路徑：{skill.get('path', 'Unknown')}

狀態：✅ 可用
"""
    
    query.edit_message_text(
        text=text,
        reply_markup=create_back_menu()
    )


def show_page(query, page: int):
    """顯示分頁"""
    # 實現分頁功能
    query.edit_message_text(
        text=f"📄 第 {page} 頁\n\n選擇一個技能：",
        reply_markup=create_main_menu()
    )
