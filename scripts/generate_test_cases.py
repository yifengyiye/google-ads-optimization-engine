"""测试用例生成脚本"""

import json
import random
import sys
from datetime import datetime
from typing import List
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from app.schemas.input_models import GoogleAdsRecord


def generate_test_data() -> List[GoogleAdsRecord]:
    """生成测试数据"""
    records = []
    
    # 测试场景1: CTR < 1% 的暂停案例
    records.append(GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c001",
        ad_group_id="ag001",
        ad_id="a001",
        campaign_name="Search Campaign - Low CTR",
        ad_group_name="Poor Performing Keywords",
        ad_name="Ad Variant A",
        campaign_type="SEARCH",
        objective="SALES",
        spend=100.0,
        impressions=5000,
        clicks=40,  # CTR = 0.8%
        conversions=1,
        conversion_value=150.0,
        quality_score=3,
        days_running=10
    ))
    
    # 测试场景2: Quality Score = 2 的优化案例
    records.append(GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c002",
        ad_group_id="ag002",
        ad_id="a002",
        campaign_name="Search Campaign - Low Quality Score",
        ad_group_name="Low Quality Keywords",
        ad_name="Ad Variant B",
        campaign_type="SEARCH",
        objective="SALES",
        spend=200.0,
        impressions=3000,
        clicks=60,
        conversions=2,
        conversion_value=400.0,
        quality_score=2,
        expected_ctr="BELOW_AVERAGE",
        ad_relevance="BELOW_AVERAGE",
        landing_page_exp="BELOW_AVERAGE",
        days_running=14
    ))
    
    # 测试场景3: Shopping ROAS < 2 的 Feed 优化案例
    records.append(GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c003",
        ad_group_id="ag003",
        ad_id="a003",
        campaign_name="Shopping Campaign - Low ROAS",
        ad_group_name="General Products",
        ad_name="Shopping Ad",
        campaign_type="SHOPPING",
        objective="SALES",
        spend=300.0,
        impressions=10000,
        clicks=300,
        conversions=3,
        conversion_value=500.0,  # ROAS = 1.67
        product_title="Generic Product",
        product_price=29.99,
        product_category="Electronics",
        days_running=7
    ))
    
    # 测试场景4: PMax 无转化的素材优化案例
    records.append(GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c004",
        ad_group_id="ag004",
        ad_id="a004",
        campaign_name="PMax Campaign - No Conversions",
        ad_group_name="Asset Group 1",
        ad_name="PMax Ad",
        campaign_type="PERFORMANCE_MAX",
        objective="SALES",
        spend=250.0,
        impressions=8000,
        clicks=200,
        conversions=0,
        conversion_value=0.0,
        days_running=10
    ))
    
    # 测试场景5: CPA > target * 1.5 的止损案例
    records.append(GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c005",
        ad_group_id="ag005",
        ad_id="a005",
        campaign_name="Search Campaign - High CPA",
        ad_group_name="Expensive Keywords",
        ad_name="Ad Variant C",
        campaign_type="SEARCH",
        objective="LEADS",
        spend=450.0,
        impressions=2000,
        clicks=100,
        conversions=3,
        conversion_value=0.0,  # CPA = 150
        target_cpa=100.0,
        days_running=7
    ))
    
    # 测试场景6: ROAS 达标 + Impression Share < 80% 的扩量案例
    records.append(GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c006",
        ad_group_id="ag006",
        ad_id="a006",
        campaign_name="Search Campaign - Good ROAS",
        ad_group_name="High Value Keywords",
        ad_name="Ad Variant D",
        campaign_type="SEARCH",
        objective="SALES",
        spend=200.0,
        impressions=4000,
        clicks=100,
        conversions=8,
        conversion_value=800.0,  # ROAS = 4
        target_roas=3.0,
        days_running=14
    ))
    
    # 测试场景7: Video completion < 20% 的创意优化案例
    records.append(GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c007",
        ad_group_id="ag007",
        ad_id="a007",
        campaign_name="Video Campaign - Low Completion",
        ad_group_name="Awareness Campaign",
        ad_name="Video Ad",
        campaign_type="VIDEO",
        objective="AWARENESS",
        spend=150.0,
        impressions=15000,
        clicks=300,
        interactions=200,
        video_views=1000,
        video_quartile_25=500,
        video_quartile_50=300,
        video_quartile_75=200,
        video_quartile_100=150,  # Completion rate = 15%
        days_running=5
    ))
    
    # 测试场景8: 正常表现的广告
    records.append(GoogleAdsRecord(
        date="2026-04-08",
        account_id="123-456-7890",
        campaign_id="c008",
        ad_group_id="ag008",
        ad_id="a008",
        campaign_name="Search Campaign - Normal Performance",
        ad_group_name="Balanced Keywords",
        ad_name="Ad Variant E",
        campaign_type="SEARCH",
        objective="SALES",
        spend=150.0,
        impressions=3000,
        clicks=90,  # CTR = 3%
        conversions=4,
        conversion_value=600.0,  # ROAS = 4
        quality_score=7,
        days_running=7
    ))
    
    return records


def save_test_data(records: List[GoogleAdsRecord], filename: str = "test_data.json"):
    """保存测试数据到文件"""
    data = {
        "account_id": "123-456-7890",
        "analysis_date": "2026-04-08",
        "target_cpa": 100.0,
        "target_roas": 3.0,
        "records": [record.model_dump() for record in records]
    }
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    test_records = generate_test_data()
    save_test_data(test_records, "test_cases.json")
    print(f"生成了 {len(test_records)} 条测试数据，已保存到 test_cases.json")