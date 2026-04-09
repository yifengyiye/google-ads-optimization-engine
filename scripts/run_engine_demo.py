"""引擎演示脚本"""

import json
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from app.services.recommendation_service import RecommendationService
from app.schemas.input_models import GoogleAdsRecord


def run_demo():
    """运行演示"""
    print("=== Google Ads 优化引擎演示 ===")
    
    # 创建推荐服务实例
    service = RecommendationService()
    
    # 生成测试数据
    test_records = [
        # 测试场景1: CTR < 1% 的暂停案例
        GoogleAdsRecord(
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
        ),
        
        # 测试场景2: Quality Score = 2 的优化案例
        GoogleAdsRecord(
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
        ),
        
        # 测试场景3: ROAS 达标 + Impression Share < 80% 的扩量案例
        GoogleAdsRecord(
            date="2026-04-08",
            account_id="123-456-7890",
            campaign_id="c003",
            ad_group_id="ag003",
            ad_id="a003",
            campaign_name="Search Campaign - Good ROAS",
            ad_group_name="High Value Keywords",
            ad_name="Ad Variant C",
            campaign_type="SEARCH",
            objective="SALES",
            spend=200.0,
            impressions=4000,
            clicks=100,
            conversions=8,
            conversion_value=800.0,  # ROAS = 4
            target_roas=3.0,
            days_running=14
        )
    ]
    
    # 批量分析
    results = service.analyze_batch(test_records)
    
    # 输出结果
    print(f"\n分析完成，共处理 {len(results)} 条广告记录")
    
    for i, result in enumerate(results, 1):
        print(f"\n--- 广告 {i} 分析结果 ---")
        print(f"广告名称: {test_records[i-1].ad_name}")
        print(f"广告系列: {test_records[i-1].campaign_name}")
        print(f"风险等级: {result.risk_level}")
        print(f"主要动作: {result.primary_action}")
        print(f"诊断摘要: {result.diagnosis_summary}")
        
        if result.matched_rules:
            print("\n匹配规则:")
            for rule in result.matched_rules:
                print(f"- {rule.severity.upper()}: {rule.recommendation}")
        
        if result.secondary_actions:
            print("\n次要建议:")
            for action in result.secondary_actions:
                print(f"- {action}")


if __name__ == "__main__":
    run_demo()