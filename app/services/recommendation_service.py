"""推荐服务"""

from typing import List, Dict, Any
from app.schemas.input_models import GoogleAdsRecord
from app.schemas.output_models import AnalysisResult, Metrics, MatchedRule, GoogleAdsSpecific
from app.schemas.rule_models import Rule
from app.services.metric_service import GoogleAdsMetricService
from app.services.rule_engine import RuleEngine
from app.rules.rule_loader import RuleLoader
from app.config import settings


class RecommendationService:
    """推荐服务"""
    
    def __init__(self):
        self.metric_service = GoogleAdsMetricService()
        self.rule_engine = RuleEngine()
        self.rules = RuleLoader.load_rules()
    
    def analyze_record(self, record: GoogleAdsRecord) -> AnalysisResult:
        """分析单条记录"""
        # 计算指标
        metrics = self.metric_service.compute_metrics(record)
        
        # 获取上下文标记
        context = self.metric_service.get_context_tags(record, metrics)
        
        # 添加目标值到上下文
        if record.target_cpa:
            context['target_cpa'] = record.target_cpa
        else:
            context['target_cpa'] = settings.default_target_cpa
        
        if record.target_roas:
            context['target_roas'] = record.target_roas
        else:
            context['target_roas'] = settings.default_target_roas
        
        # 根据广告类型过滤规则
        filtered_rules = RuleLoader.get_rules_by_campaign_type(record.campaign_type, self.rules)
        filtered_rules = RuleLoader.get_rules_by_objective(record.objective, filtered_rules)
        
        # 匹配规则
        matched_rules = self.rule_engine.match_rules(filtered_rules, record, metrics, context)
        
        # 解决规则冲突
        resolved_rules = self.rule_engine.resolve_conflicts(matched_rules)
        
        # 生成匹配规则对象
        matched_rules_obj = [
            MatchedRule(
                rule_id=rule.id,
                name=rule.name,
                severity=rule.severity,
                category=rule.category,
                recommendation=rule.recommendation,
                rationale=rule.rationale
            )
            for rule in resolved_rules
        ]
        
        # 确定主要动作和风险等级
        primary_action, risk_level, primary_action_category = self._determine_primary_action(resolved_rules)
        
        # 生成诊断摘要
        diagnosis_summary = self._generate_diagnosis_summary(resolved_rules, metrics)
        
        # 获取Google Ads特有信息
        google_ads_specific = self.metric_service.get_google_ads_specific(record)
        
        # 生成次要动作建议
        secondary_actions = self._generate_secondary_actions(resolved_rules, metrics)
        
        # 创建记录ID
        record_id = f"{record.campaign_id}_{record.ad_group_id}_{record.ad_id}"
        
        # 创建分析结果
        result = AnalysisResult(
            record_id=record_id,
            record_type="ad",
            campaign_type=record.campaign_type,
            objective=record.objective,
            diagnosis_summary=diagnosis_summary,
            risk_level=risk_level,
            primary_action=primary_action,
            primary_action_category=primary_action_category,
            matched_rules=matched_rules_obj,
            secondary_actions=secondary_actions,
            metrics=metrics,
            google_ads_specific=google_ads_specific
        )
        
        return result
    
    def _determine_primary_action(self, rules: List[Rule]) -> tuple:
        """确定主要动作和风险等级"""
        if not rules:
            return "OBSERVE", "none", "none"
        
        # 按优先级排序规则
        sorted_rules = sorted(rules, key=lambda r: settings.action_priority.get(r.action_type, 100))
        
        # 获取优先级最高的规则
        primary_rule = sorted_rules[0]
        
        return primary_rule.action_type, primary_rule.severity, primary_rule.category
    
    def _generate_diagnosis_summary(self, rules: List[Rule], metrics: Metrics) -> str:
        """生成诊断摘要"""
        if not rules:
            return "广告表现正常，暂无优化建议。"
        
        # 获取优先级最高的规则
        primary_rule = sorted(rules, key=lambda r: r.priority_score, reverse=True)[0]
        
        # 根据规则类别生成摘要
        if primary_rule.category == "click":
            return f"点击层表现不佳（CTR: {metrics.ctr:.2%}），建议优化创意和关键词相关性。"
        elif primary_rule.category == "conversion":
            return f"转化表现不佳（ROAS: {metrics.roas:.2f}, CPA: ${metrics.cpa:.2f}），建议优化转化路径。"
        elif primary_rule.category == "cost":
            return f"成本控制问题（CPA: ${metrics.cpa:.2f}），建议调整出价策略。"
        elif primary_rule.category == "quality":
            return f"质量得分偏低，建议优化关键词与广告文案相关性。"
        elif primary_rule.category == "creative":
            return "创意表现不佳，建议更新广告素材。"
        elif primary_rule.category == "scale":
            return f"广告表现良好（ROAS: {metrics.roas:.2f}），建议适当扩量。"
        else:
            return primary_rule.recommendation[:100] + "..."
    
    def _generate_secondary_actions(self, rules: List[Rule], metrics: Metrics) -> List[str]:
        """生成次要动作建议"""
        actions = []
        
        # 根据指标添加通用建议
        if metrics.ctr is not None and metrics.ctr < 0.01:
            actions.append("检查搜索词报告，添加否定关键词")
        
        if metrics.cpc is not None and metrics.cpc > 5.0:
            actions.append("优化关键词出价策略")
        
        if metrics.cvr is not None and metrics.cvr < 0.02:
            actions.append("测试新的广告文案变体")
        
        if metrics.roas is not None and metrics.roas < 1.0:
            actions.append("优化着陆页加载速度")
        
        # 去重并限制数量
        unique_actions = []
        for action in actions:
            if action not in unique_actions:
                unique_actions.append(action)
        
        return unique_actions[:3]
    
    def analyze_batch(self, records: List[GoogleAdsRecord]) -> List[AnalysisResult]:
        """批量分析记录"""
        results = []
        for record in records:
            result = self.analyze_record(record)
            results.append(result)
        return results