"""指标计算测试"""

import pytest
from app.services.metric_service import GoogleAdsMetricService
from app.schemas.input_models import GoogleAdsRecord


def test_ctr_calculation():
    """测试CTR计算"""
    service = GoogleAdsMetricService()
    
    # 正常情况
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
        clicks=50
    )
    
    metrics = service.compute_metrics(record)
    assert metrics.ctr == 0.05  # 5%
    
    # 除零情况
    record.clicks = 0
    metrics = service.compute_metrics(record)
    assert metrics.ctr == 0


def test_cpa_calculation():
    """测试CPA计算"""
    service = GoogleAdsMetricService()
    
    # 正常情况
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
        conversions=5
    )
    
    metrics = service.compute_metrics(record)
    assert metrics.cpa == 20.0
    
    # 零转化情况
    record.conversions = 0
    metrics = service.compute_metrics(record)
    assert metrics.cpa is None


def test_roas_calculation():
    """测试ROAS计算"""
    service = GoogleAdsMetricService()
    
    # 正常情况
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
        conversion_value=300.0
    )
    
    metrics = service.compute_metrics(record)
    assert metrics.roas == 3.0
    
    # 零花费情况
    record.spend = 0
    metrics = service.compute_metrics(record)
    assert metrics.roas is None


def test_sample_size_ok():
    """测试样本量判断"""
    service = GoogleAdsMetricService()
    
    # 样本量足够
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
        impressions=2000,
        clicks=100,
        conversions=5,
        days_running=10
    )
    
    assert service.is_sample_size_ok(record) is True
    
    # 样本量不足（曝光不够）
    record.impressions = 500
    assert service.is_sample_size_ok(record) is False
    
    # 样本量不足（点击不够）
    record.impressions = 2000
    record.clicks = 20
    assert service.is_sample_size_ok(record) is False


def test_quality_score_tier():
    """测试质量得分等级"""
    service = GoogleAdsMetricService()
    
    assert service.get_quality_score_tier(1) == "low"
    assert service.get_quality_score_tier(3) == "low"
    assert service.get_quality_score_tier(4) == "medium"
    assert service.get_quality_score_tier(6) == "medium"
    assert service.get_quality_score_tier(7) == "high"
    assert service.get_quality_score_tier(10) == "high"
    assert service.get_quality_score_tier(None) is None