"""推荐服务测试"""

import pytest
from app.services.recommendation_service import RecommendationService
from app.schemas.input_models import GoogleAdsRecord


def test_recommendation_service():
    """测试推荐服务"""
    service = RecommendationService()
    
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
        days_running=7,
        target_roas=3.0
    )
    
    # 分析记录
    result = service.analyze_record(record)
    
    # 验证结果
    assert result.record_id == "c001_ag001_a001"
    assert result.record_type == "ad"
    assert result.campaign_type == "SEARCH"
    assert result.objective == "SALES"
    
    # 验证指标计算
    assert result.metrics.ctr == 0.05
    assert result.metrics.cpa == 20.0
    assert result.metrics.roas == 3.0
    
    # 验证诊断摘要
    assert result.diagnosis_summary is not None


def test_batch_analysis():
    """测试批量分析"""
    service = RecommendationService()
    
    # 创建多条测试记录
    records = [
        GoogleAdsRecord(
            date="2026-04-08",
            account_id="123-456-7890",
            campaign_id="c001",
            ad_group_id="ag001",
            ad_id="a001",
            campaign_name="Campaign 1",
            ad_group_name="Ad Group 1",
            ad_name="Ad 1",
            campaign_type="SEARCH",
            objective="SALES",
            spend=100.0,
            impressions=1000,
            clicks=50,
            conversions=5,
            conversion_value=300.0,
            days_running=7
        ),
        GoogleAdsRecord(
            date="2026-04-08",
            account_id="123-456-7890",
            campaign_id="c002",
            ad_group_id="ag002",
            ad_id="a002",
            campaign_name="Campaign 2",
            ad_group_name="Ad Group 2",
            ad_name="Ad 2",
            campaign_type="SHOPPING",
            objective="SALES",
            spend=200.0,
            impressions=2000,
            clicks=100,
            conversions=8,
            conversion_value=800.0,
            days_running=7
        )
    ]
    
    # 批量分析
    results = service.analyze_batch(records)
    
    # 验证结果
    assert len(results) == 2
    assert results[0].record_id == "c001_ag001_a001"
    assert results[1].record_id == "c002_ag002_a002"
    
    # 验证不同广告类型的分析
    assert results[0].campaign_type == "SEARCH"
    assert results[1].campaign_type == "SHOPPING"


def test_low_performance_ad():
    """测试低表现广告"""
    service = RecommendationService()
    
    # 创建低表现广告记录
    record = GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c001",
        ad_group_id="ag001",
        ad_id="a001",
        campaign_name="Low Performance Campaign",
        ad_group_name="Poor Keywords",
        ad_name="Low CTR Ad",
        campaign_type="SEARCH",
        objective="SALES",
        spend=100.0,
        impressions=5000,
        clicks=40,  # CTR = 0.8%
        conversions=1,
        conversion_value=150.0,
        quality_score=3,
        days_running=10
    )
    
    # 分析记录
    result = service.analyze_record(record)
    
    # 验证结果
    assert result.metrics.ctr == 0.008  # 0.8%
    assert result.metrics.roas == 1.5
    assert result.diagnosis_summary is not None


def test_high_performance_ad():
    """测试高表现广告"""
    service = RecommendationService()
    
    # 创建高表现广告记录
    record = GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c001",
        ad_group_id="ag001",
        ad_id="a001",
        campaign_name="High Performance Campaign",
        ad_group_name="High Value Keywords",
        ad_name="High ROAS Ad",
        campaign_type="SEARCH",
        objective="SALES",
        spend=200.0,
        impressions=4000,
        clicks=100,
        conversions=8,
        conversion_value=800.0,
        quality_score=9,
        days_running=14,
        target_roas=3.0
    )
    
    # 分析记录
    result = service.analyze_record(record)
    
    # 验证结果
    assert result.metrics.ctr == 0.025  # 2.5%
    assert result.metrics.roas == 4.0
    assert result.metrics.cpa == 25.0
    assert result.risk_level == "low"
    assert result.primary_action == "SCALE"