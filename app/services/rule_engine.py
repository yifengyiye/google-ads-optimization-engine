"""规则引擎"""

from typing import List, Dict, Any, Optional
from app.schemas.rule_models import Rule, Condition
from app.schemas.input_models import GoogleAdsRecord
from app.schemas.output_models import Metrics
from app.config import settings


class RuleEngine:
    """规则引擎"""
    
    def __init__(self):
        self.action_priority = settings.action_priority
    
    def evaluate_condition(self, condition: Condition, record: GoogleAdsRecord, metrics: Metrics, context: Dict[str, Any]) -> bool:
        """评估单个条件"""
        # 获取字段值
        field_value = self._get_field_value(condition.field, record, metrics, context)
        
        # 如果字段值为None，条件不满足
        if field_value is None:
            return False
        
        # 根据操作符进行判断
        if condition.operator == "is_true":
            return field_value is True
        elif condition.operator == "is_false":
            return field_value is False
        
        # 如果条件值为None，条件不满足
        if condition.value is None and condition.value_ref is None:
            return False
        
        # 获取实际比较值
        compare_value = condition.value
        if condition.value_ref:
            compare_value = self._get_field_value(condition.value_ref, record, metrics, context)
            if compare_value is None:
                return False
        
        # 如果有乘数，应用乘数
        if condition.multiplier:
            compare_value = compare_value * condition.multiplier
        
        # 数值和其他比较
        if condition.operator == "lt":
            return field_value < compare_value
        elif condition.operator == "lte":
            return field_value <= compare_value
        elif condition.operator == "gt":
            return field_value > compare_value
        elif condition.operator == "gte":
            return field_value >= compare_value
        elif condition.operator == "eq":
            return field_value == compare_value
        elif condition.operator == "neq":
            return field_value != compare_value
        elif condition.operator == "between":
            return compare_value[0] <= field_value <= compare_value[1]
        elif condition.operator == "in":
            return field_value in compare_value
        elif condition.operator == "not_in":
            return field_value not in compare_value
        
        return False
    
    def evaluate_rule(self, rule: Rule, record: GoogleAdsRecord, metrics: Metrics, context: Dict[str, Any]) -> bool:
        """评估规则是否匹配"""
        # 检查所有条件是否都满足
        for condition in rule.conditions:
            if not self.evaluate_condition(condition, record, metrics, context):
                return False
        return True
    
    def match_rules(self, rules: List[Rule], record: GoogleAdsRecord, metrics: Metrics, context: Dict[str, Any]) -> List[Rule]:
        """匹配所有规则"""
        matched_rules = []
        for rule in rules:
            if self.evaluate_rule(rule, record, metrics, context):
                matched_rules.append(rule)
        return matched_rules
    
    def _get_field_value(self, field: str, record: GoogleAdsRecord, metrics: Metrics, context: Dict[str, Any]) -> Any:
        """获取字段值"""
        # 首先从上下文获取
        if field in context:
            return context[field]
        
        # 从指标获取
        metrics_dict = metrics.model_dump()
        if field in metrics_dict:
            return metrics_dict[field]
        
        # 从记录获取
        record_dict = record.model_dump()
        if field in record_dict:
            return record_dict[field]
        
        return None
    
    def resolve_conflicts(self, matched_rules: List[Rule]) -> List[Rule]:
        """解决规则冲突"""
        if not matched_rules:
            return []
        
        # 按动作优先级排序
        sorted_rules = sorted(matched_rules, key=lambda r: self.action_priority.get(r.action_type, 100))
        
        # 按类别分组，保留每个类别中优先级最高的规则
        category_rules = {}
        for rule in sorted_rules:
            if rule.category not in category_rules:
                category_rules[rule.category] = rule
            else:
                # 如果已有同类别规则，比较优先级分数
                existing_rule = category_rules[rule.category]
                if rule.priority_score > existing_rule.priority_score:
                    category_rules[rule.category] = rule
        
        # 返回去重后的规则列表
        result = list(category_rules.values())
        
        # 按优先级分数排序
        result.sort(key=lambda r: r.priority_score, reverse=True)
        
        # 最多返回5条建议
        return result[:5]