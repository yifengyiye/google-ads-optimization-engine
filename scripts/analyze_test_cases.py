"""分析测试用例"""

import json
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from app.services.recommendation_service import RecommendationService
from app.schemas.input_models import GoogleAdsRecord


def analyze_test_cases():
    """分析测试用例"""
    print("=== 分析测试用例 ===")
    
    # 读取测试数据
    with open("test_cases.json", 'r', encoding='utf-8') as f:
        test_data = json.load(f)
    
    # 转换为GoogleAdsRecord对象
    records = []
    for record_data in test_data['records']:
        record = GoogleAdsRecord(**record_data)
        records.append(record)
    
    # 创建推荐服务实例
    service = RecommendationService()
    
    # 批量分析
    results = service.analyze_batch(records)
    
    # 输出结果
    print(f"\n分析完成，共处理 {len(results)} 条广告记录")
    
    for i, (result, record) in enumerate(zip(results, records), 1):
        print(f"\n=== 测试场景 {i} ===")
        print(f"广告名称: {record.ad_name}")
        print(f"广告系列: {record.campaign_name}")
        print(f"广告类型: {record.campaign_type}")
        print(f"投放目标: {record.objective}")
        print(f"风险等级: {result.risk_level}")
        print(f"主要动作: {result.primary_action}")
        print(f"诊断摘要: {result.diagnosis_summary}")
        
        # 打印关键指标
        print(f"\n关键指标:")
        print(f"  - 花费: ${record.spend:.2f}")
        print(f"  - 曝光: {record.impressions}")
        print(f"  - 点击: {record.clicks}")
        print(f"  - 转化: {record.conversions}")
        if result.metrics.ctr is not None:
            print(f"  - CTR: {result.metrics.ctr:.2%}")
        if result.metrics.cpa is not None:
            print(f"  - CPA: ${result.metrics.cpa:.2f}")
        if result.metrics.roas is not None:
            print(f"  - ROAS: {result.metrics.roas:.2f}")
        
        if result.matched_rules:
            print("\n匹配规则:")
            for rule in result.matched_rules:
                print(f"  - {rule.severity.upper()}: {rule.recommendation}")
        
        if result.secondary_actions:
            print("\n次要建议:")
            for action in result.secondary_actions:
                print(f"  - {action}")


if __name__ == "__main__":
    analyze_test_cases()