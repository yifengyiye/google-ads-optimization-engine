"""FastAPI 主程序"""

from typing import Dict, Any
from fastapi import FastAPI, HTTPException
from app.schemas.input_models import AnalysisRequest
from app.schemas.output_models import AnalysisResult, AnalysisSummary, RiskDistribution, ActionSummary, CategoryBreakdown, CampaignTypeBreakdown
from app.services.recommendation_service import RecommendationService
from app.rules.rule_loader import RuleLoader
from app.config import settings
import uvicorn

# 创建FastAPI应用
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Google Ads 广告诊断与优化建议引擎",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 创建推荐服务实例
recommendation_service = RecommendationService()


@app.post("/analyze", response_model=Dict[str, Any])
async def analyze(request: AnalysisRequest) -> Dict[str, Any]:
    """批量分析广告数据"""
    try:
        # 批量分析记录
        results = recommendation_service.analyze_batch(request.records)
        
        # 生成汇总报告
        summary = generate_summary(results)
        
        # 返回结果
        return {
            "account_id": request.account_id,
            "analysis_date": request.analysis_date,
            "engine_version": settings.app_version,
            "rule_version": "2026-04-08",
            "results": [result.model_dump() for result in results],
            "summary": summary.model_dump()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"分析失败: {str(e)}")


@app.get("/rules", response_model=Dict[str, Any])
async def get_rules() -> Dict[str, Any]:
    """获取规则列表"""
    rules = RuleLoader.load_rules()
    
    # 统计规则信息
    rules_by_category = {}
    for rule in rules:
        if rule.category not in rules_by_category:
            rules_by_category[rule.category] = 0
        rules_by_category[rule.category] += 1
    
    return {
        "rule_version": "2026-04-08",
        "total_rules": len(rules),
        "enabled_rules": len([r for r in rules if r.enabled]),
        "rules_by_category": rules_by_category,
        "rules": [
            {
                "id": rule.id,
                "name": rule.name,
                "enabled": rule.enabled,
                "category": rule.category,
                "severity": rule.severity,
                "action_type": rule.action_type
            }
            for rule in rules
        ]
    }


@app.get("/health", response_model=Dict[str, Any])
async def health_check() -> Dict[str, Any]:
    """健康检查"""
    rules = RuleLoader.load_rules()
    
    return {
        "status": "healthy",
        "engine_version": settings.app_version,
        "rule_version": "2026-04-08",
        "uptime": "0d 0h 0m",
        "rules_loaded": len(rules)
    }


def generate_summary(results: list[AnalysisResult]) -> AnalysisSummary:
    """生成分析汇总"""
    # 统计基本信息
    campaign_ids = set()
    ad_group_ids = set()
    ad_ids = set()
    
    risk_distribution = {"high": 0, "medium": 0, "low": 0, "none": 0}
    action_summary = {
        "PAUSE": 0, "FIX_TRACKING": 0, "FIX_LANDING_PAGE": 0,
        "FIX_CHECKOUT": 0, "FIX_FEED": 0, "REPLACE_CREATIVE": 0,
        "OPTIMIZE_KEYWORDS": 0, "EXPAND_AUDIENCE": 0, "OBSERVE": 0, "SCALE": 0
    }
    
    category_breakdown = {
        "click": {"issues": 0, "primary_action": "none"},
        "conversion": {"issues": 0, "primary_action": "none"},
        "cost": {"issues": 0, "primary_action": "none"},
        "quality": {"issues": 0, "primary_action": "none"},
        "creative": {"issues": 0, "primary_action": "none"}
    }
    
    campaign_type_breakdown = {
        "SEARCH": {"records": 0, "issues": 0},
        "SHOPPING": {"records": 0, "issues": 0},
        "DISPLAY": {"records": 0, "issues": 0},
        "VIDEO": {"records": 0, "issues": 0},
        "PERFORMANCE_MAX": {"records": 0, "issues": 0}
    }
    
    # 统计问题类型
    issue_counts = {}
    
    for result in results:
        # 统计基本信息
        campaign_ids.add(result.record_id.split('_')[0])
        ad_group_ids.add(result.record_id.split('_')[1])
        ad_ids.add(result.record_id.split('_')[2])
        
        # 统计风险等级
        if result.risk_level in risk_distribution:
            risk_distribution[result.risk_level] += 1
        
        # 统计动作类型
        if result.primary_action in action_summary:
            action_summary[result.primary_action] += 1
        
        # 统计类别
        if result.primary_action_category in category_breakdown:
            category_breakdown[result.primary_action_category]["issues"] += 1
            if category_breakdown[result.primary_action_category]["primary_action"] == "none":
                category_breakdown[result.primary_action_category]["primary_action"] = result.primary_action
        
        # 统计广告类型
        if result.campaign_type in campaign_type_breakdown:
            campaign_type_breakdown[result.campaign_type]["records"] += 1
            if result.risk_level != "none":
                campaign_type_breakdown[result.campaign_type]["issues"] += 1
        
        # 统计问题类型
        for rule in result.matched_rules:
            issue_key = f"{rule.category}: {rule.recommendation[:50]}"
            issue_counts[issue_key] = issue_counts.get(issue_key, 0) + 1
    
    # 生成top issues
    sorted_issues = sorted(issue_counts.items(), key=lambda x: x[1], reverse=True)
    top_issues = [f"{count} 个广告 {issue}" for issue, count in sorted_issues[:5]]
    
    return AnalysisSummary(
        total_campaigns=len(campaign_ids),
        total_ad_groups=len(ad_group_ids),
        total_ads=len(ad_ids),
        records_analyzed=len(results),
        risk_distribution=RiskDistribution(**risk_distribution),
        action_summary=ActionSummary(**action_summary),
        category_breakdown=CategoryBreakdown(**category_breakdown),
        campaign_type_breakdown=CampaignTypeBreakdown(**campaign_type_breakdown),
        top_issues=top_issues
    )


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)