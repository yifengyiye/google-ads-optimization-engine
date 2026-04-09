"""规则加载器"""

import yaml
from typing import List
from pathlib import Path
from app.schemas.rule_models import Rule
from app.config import get_rules_file_path


class RuleLoader:
    """规则加载器"""
    
    @staticmethod
    def load_rules() -> List[Rule]:
        """加载规则配置文件"""
        rules_file_path = get_rules_file_path()
        
        if not rules_file_path.exists():
            raise FileNotFoundError(f"规则文件不存在: {rules_file_path}")
        
        with open(rules_file_path, 'r', encoding='utf-8') as f:
            rules_data = yaml.safe_load(f)
        
        # 转换为Rule对象列表
        rules = []
        for rule_data in rules_data:
            rule = Rule(**rule_data)
            rules.append(rule)
        
        # 只返回启用的规则
        enabled_rules = [rule for rule in rules if rule.enabled]
        return enabled_rules
    
    @staticmethod
    def get_rules_by_campaign_type(campaign_type: str, rules: List[Rule]) -> List[Rule]:
        """根据广告类型过滤规则"""
        filtered_rules = []
        for rule in rules:
            if rule.campaign_type is None or rule.campaign_type == campaign_type:
                filtered_rules.append(rule)
        return filtered_rules
    
    @staticmethod
    def get_rules_by_objective(objective: str, rules: List[Rule]) -> List[Rule]:
        """根据目标过滤规则"""
        filtered_rules = []
        for rule in rules:
            if rule.objective is None or rule.objective == objective:
                filtered_rules.append(rule)
        return filtered_rules
    
    @staticmethod
    def get_rules_by_level(level: str, rules: List[Rule]) -> List[Rule]:
        """根据层级过滤规则"""
        filtered_rules = []
        for rule in rules:
            if rule.level == level:
                filtered_rules.append(rule)
        return filtered_rules