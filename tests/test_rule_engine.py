"""规则引擎测试"""

import pytest
from app.services.rule_engine import RuleEngine
from app.schemas.input_models import GoogleAdsRecord
from app.schemas.output_models import Metrics
from app.schemas.rule_models import Rule, Condition


def test_rule_matching():
    """测试规则匹配"""
    engine = RuleEngine()
    
    # 创建测试记录
    record = GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c001",
        ad_group_id="ag001",
        ad_id="a001",
        campaign_name="Test Campaign",
        ad_group_name="Test Ad Group",
        ad_name="Test Ad",
        campaign_type="SEARCH",
        objective="SALES",
        spend=100.0,
        impressions=1000,
        clicks=50,
        conversions=5,
        conversion_value=300.0,
        quality_score=7,
        days_running=7
    )
    
    # 计算指标
    metrics = Metrics(
        ctr=0.05,
        cpc=2.0,
        cpm=100.0,
        cpa=20.0,
        roas=3.0,
        cvr=0.1
    )
    
    # 创建测试规则
    rules = [
        Rule(
            id="test_rule_1",
            name="high_roas_rule",
            enabled=True,
            level="campaign",
            campaign_type="SEARCH",
            objective="SALES",
            category="scale",
            severity="low",
            action_type="SCALE",
            conditions=[
                Condition(field="roas", operator="gte", value=3.0),
                Condition(field="conversions", operator="gte", value=3)
            ],
            recommendation="ROAS 达标，建议扩量",
            rationale="ROAS >= 3.0",
            priority_score=60,
            tags=["roas", "scale"]
        ),
        Rule(
            id="test_rule_2",
            name="low_ctr_rule",
            enabled=True,
            level="ad_group",
            campaign_type="SEARCH",
            objective="SALES",
            category="click",
            severity="high",
            action_type="PAUSE",
            conditions=[
                Condition(field="ctr", operator="lt", value=0.01),
                Condition(field="impressions", operator="gte", value=1000)
            ],
            recommendation="CTR 过低，建议暂停",
            rationale="CTR < 1%",
            priority_score=95,
            tags=["ctr", "pause"]
        )
    ]
    
    # 创建上下文
    context = {
        "sample_size_ok": True,
        "target_roas": 3.0,
        "target_cpa": 50.0
    }
    
    # 匹配规则
    matched_rules = engine.match_rules(rules, record, metrics, context)
    
    # 验证结果
    assert len(matched_rules) == 1
    assert matched_rules[0].id == "test_rule_1"


def test_condition_evaluation():
    """测试条件评估"""
    engine = RuleEngine()
    
    # 创建测试记录
    record = GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c001",
        ad_group_id="ag001",
        ad_id="a001",
        campaign_name="Test Campaign",
        ad_group_name="Test Ad Group",
        ad_name="Test Ad",
        campaign_type="SEARCH",
        objective="SALES",
        spend=100.0,
        impressions=1000,
        clicks=50,
        conversions=5,
        conversion_value=300.0,
        quality_score=7,
        days_running=7
    )
    
    # 计算指标
    metrics = Metrics(
        ctr=0.05,
        cpa=20.0,
        roas=3.0
    )
    
    # 创建上下文
    context = {
        "sample_size_ok": True,
        "target_roas": 3.0,
        "target_cpa": 50.0
    }
    
    # 测试各种条件
    conditions = [
        # 数值比较
        Condition(field="ctr", operator="gt", value=0.01),
        Condition(field="cpa", operator="lt", value=50.0),
        Condition(field="roas", operator="gte", value=3.0),
        
        # 引用字段
        Condition(field="roas", operator="gte", value_ref="target_roas"),
        
        # 引用字段加乘数
        Condition(field="cpa", operator="lt", value_ref="target_cpa", multiplier=0.8),
        
        # 布尔值
        Condition(field="sample_size_ok", operator="is_true"),
        
        # 不满足的条件
        Condition(field="ctr", operator="lt", value=0.01),
        Condition(field="roas", operator="lt", value=2.0)
    ]
    
    expected_results = [True, True, True, True, True, True, False, False]
    
    for condition, expected in zip(conditions, expected_results):
        result = engine.evaluate_condition(condition, record, metrics, context)
        assert result == expected, f"Condition {condition.field} {condition.operator} {condition.value} failed"


def test_rule_conflict_resolution():
    """测试规则冲突解决"""
    engine = RuleEngine()
    
    # 创建冲突的规则
    rules = [
        Rule(
            id="rule1",
            name="rule1",
            enabled=True,
            level="campaign",
            category="cost",
            severity="high",
            action_type="PAUSE",
            conditions=[Condition(field="cpa", operator="gt", value=100.0)],
            recommendation="CPA过高，建议暂停",
            rationale="CPA > 100",
            priority_score=100,
            tags=["cpa", "pause"]
        ),
        Rule(
            id="rule2",
            name="rule2",
            enabled=True,
            level="campaign",
            category="cost",
            severity="medium",
            action_type="OPTIMIZE",
            conditions=[Condition(field="cpa", operator="gt", value=50.0)],
            recommendation="CPA偏高，建议优化",
            rationale="CPA > 50",
            priority_score=80,
            tags=["cpa", "optimize"]
        ),
        Rule(
            id="rule3",
            name="rule3",
            enabled=True,
            level="campaign",
            category="scale",
            severity="low",
            action_type="SCALE",
            conditions=[Condition(field="roas", operator="gte", value=3.0)],
            recommendation="ROAS达标，建议扩量",
            rationale="ROAS >= 3",
            priority_score=60,
            tags=["roas", "scale"]
        )
    ]
    
    # 解决冲突
    resolved_rules = engine.resolve_conflicts(rules)
    
    # 验证结果：应该只有2条规则（每个类别一条，按优先级排序）
    assert len(resolved_rules) == 2
    assert resolved_rules[0].id == "rule1"  # 成本类别中优先级最高
    assert resolved_rules[1].id == "rule3"  # 扩量类别