"""技能掃描器 - 自動偵測 OpenClaw 已安裝的技能"""
import os
import re
import yaml
from pathlib import Path
from typing import List, Dict, Any, Optional


# OpenClaw 技能目錄
SKILLS_DIR = os.path.expanduser("~/openclaw/skills")
USER_SKILLS_DIR = os.path.expanduser("~/.openclaw/workspace-frontdesk/skills")


class SkillScanner:
    """技能掃描器"""
    
    def __init__(self, skills_path: str = SKILLS_DIR):
        self.skills_path = Path(skills_path)
        self.skills: List[Dict[str, Any]] = []
    
    def scan(self) -> List[Dict[str, Any]]:
        """掃描所有技能"""
        self.skills = []
        
        if not self.skills_path.exists():
            print(f"❌ 技能目錄不存在: {self.skills_path}")
            return self.skills
        
        # 遍歷目錄
        for item in self.skills_path.iterdir():
            if item.is_dir() or item.is_symlink():
                skill_info = self._scan_skill(item)
                if skill_info:
                    self.skills.append(skill_info)
        
        print(f"✅ 掃描完成，共找到 {len(self.skills)} 個技能")
        return self.skills
    
    def _scan_skill(self, skill_path: Path) -> Optional[Dict[str, Any]]:
        """掃描單個技能"""
        skill_id = skill_path.name
        
        # 嘗試讀取 SKILL.md
        skill_md = skill_path / "SKILL.md"
        if not skill_md.exists():
            # 嘗試其他可能的名稱
            for name in ["README.md", "readme.md", "skill.md"]:
                skill_md = skill_path / name
                if skill_md.exists():
                    break
            else:
                print(f"⚠️  {skill_id}: 無 SKILL.md 文件")
                return None
        
        try:
            # 讀取文件內容
            content = skill_md.read_text(encoding="utf-8")
            
            # 解析 YAML frontmatter
            skill_info = self._parse_skill_md(content, skill_id)
            
            if skill_info:
                print(f"✅ {skill_id}: {skill_info.get('name', 'Unknown')}")
            else:
                print(f"⚠️  {skill_id}: 無法解析")
            
            return skill_info
            
        except Exception as e:
            print(f"❌ {skill_id}: 讀取失敗 - {e}")
            return None
    
    def _parse_skill_md(self, content: str, skill_id: str) -> Optional[Dict[str, Any]]:
        """解析 SKILL.md 文件"""
        skill_info = {
            "id": skill_id,
            "name": skill_id,
            "description": "",
            "category": "other",
            "path": str(self.skills_path / skill_id)
        }
        
        # 檢查是否有 YAML frontmatter
        if content.startswith("---"):
            parts = content.split("---", 2)
            if len(parts) >= 3:
                yaml_content = parts[1].strip()
                try:
                    metadata = yaml.safe_load(yaml_content)
                    if metadata:
                        skill_info["name"] = metadata.get("name", skill_id)
                        skill_info["description"] = metadata.get("description", "")
                        skill_info["category"] = metadata.get("category", "other")
                        return skill_info
                except yaml.YAMLError as e:
                    print(f"  ⚠️  YAML 解析錯誤: {e}")
        
        # 如果沒有 YAML，嘗試從 Markdown 標題提取
        lines = content.split("\n")
        for i, line in enumerate(lines):
            # 匹配 # 標題
            if line.strip().startswith("# "):
                skill_info["name"] = line.strip().replace("# ", "").strip()
                # 嘗試從下一行獲取描述
                if i + 1 < len(lines):
                    desc_line = lines[i + 1].strip()
                    if desc_line and not desc_line.startswith("#"):
                        skill_info["description"] = desc_line[:200]  # 限制長度
                break
        
        return skill_info
    
    def get_skills_by_category(self) -> Dict[str, List[Dict[str, Any]]]:
        """按分類獲取技能"""
        categories: Dict[str, List[Dict[str, Any]]] = {}
        
        for skill in self.skills:
            category = skill.get("category", "other")
            if category not in categories:
                categories[category] = []
            categories[category].append(skill)
        
        return categories
    
    def generate_buttons(self, buttons_per_row: int = 2) -> List[List[Dict[str, str]]]:
        """生成按鈕列表"""
        buttons = []
        row = []
        
        for skill in self.skills:
            # 根據分類選擇 emoji
            emoji = self._get_category_emoji(skill.get("category", "other"))
            
            button = {
                "text": f"{emoji} {skill['name']}",
                "callback_data": f"skill_{skill['id']}"
            }
            row.append(button)
            
            if len(row) >= buttons_per_row:
                buttons.append(row)
                row = []
        
        # 處理最後一行
        if row:
            buttons.append(row)
        
        return buttons
    
    def _get_category_emoji(self, category: str) -> str:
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
            "other": "📦"
        }
        return emoji_map.get(category.lower(), "📦")


def main():
    """測試掃描器"""
    print("🔍 開始掃描 OpenClaw 技能...")
    print("=" * 50)
    
    scanner = SkillScanner()
    skills = scanner.scan()
    
    print("\n" + "=" * 50)
    print(f"📊 總共掃描到 {len(skills)} 個技能\n")
    
    # 按分類顯示
    categories = scanner.get_skills_by_category()
    for category, category_skills in categories.items():
        print(f"\n📁 {category.upper()} ({len(category_skills)} 個)")
        for skill in category_skills:
            print(f"  • {skill['name']}")
            if skill.get("description"):
                print(f"    {skill['description'][:60]}...")
    
    # 顯示按鈕格式
    print("\n" + "=" * 50)
    print("📱 按鈕預覽：\n")
    buttons = scanner.generate_buttons(buttons_per_row=2)
    for row in buttons:
        buttons_text = " | ".join([b["text"][:15] for b in row])
        print(f"  {buttons_text}")
    
    print("\n✅ 掃描測試完成！")


if __name__ == "__main__":
    main()
