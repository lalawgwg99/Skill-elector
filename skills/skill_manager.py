"""技能管理器"""
import logging
from typing import Dict, List, Any, Callable


logger = logging.getLogger(__name__)


class SkillManager:
    """技能管理器"""
    
    def __init__(self):
        self.skills: Dict[str, Dict[str, Any]] = {}
        self.handlers: Dict[str, Callable] = {}
    
    def register_skill(self, skill_id: str, name: str, description: str, handler: Callable):
        """註冊技能"""
        self.skills[skill_id] = {
            "id": skill_id,
            "name": name,
            "description": description,
            "handler": handler,
            "enabled": True
        }
        self.handlers[skill_id] = handler
        logger.info(f"技能已註冊: {name} (ID: {skill_id})")
    
    def get_skill(self, skill_id: str) -> Dict[str, Any]:
        """獲取技能"""
        return self.skills.get(skill_id)
    
    def get_all_skills(self) -> List[Dict[str, Any]]:
        """獲取所有技能"""
        return list(self.skills.values())
    
    def enable_skill(self, skill_id: str):
        """啟用技能"""
        if skill_id in self.skills:
            self.skills[skill_id]["enabled"] = True
            logger.info(f"技能已啟用: {skill_id}")
    
    def disable_skill(self, skill_id: str):
        """禁用技能"""
        if skill_id in self.skills:
            self.skills[skill_id]["enabled"] = False
            logger.info(f"技能已禁用: {skill_id}")
    
    async def execute_skill(self, skill_id: str, *args, **kwargs) -> Any:
        """執行技能"""
        if skill_id not in self.handlers:
            raise ValueError(f"技能不存在: {skill_id}")
        
        skill = self.skills[skill_id]
        if not skill["enabled"]:
            raise RuntimeError(f"技能已禁用: {skill_id}")
        
        handler = self.handlers[skill_id]
        logger.info(f"執行技能: {skill_id}")
        
        return await handler(*args, **kwargs)


# 創建全局技能管理器實例
skill_manager = SkillManager()
