"""输出数据模型"""

from typing import List, Optional, Dict
from pydantic import BaseModel


class MatchedRule(BaseModel):
    """匹配规则模型"""
    rule_id: str
    name: str
    severity: str
    category: str
    recommendation: str
    rationale: str


class Metrics(BaseModel):
    """计算指标模型"""
    ctr: Optional[float] = None
    cpc: Optional[float] = None
    cpm: Optional[float] = None
    cpa: Optional[float] = None
    roas: Optional[float] = None
    cvr: Optional[float] = None
    lpv_rate: Optional[float] = None
    add_to_cart_rate: Optional[float] = None
    checkout_rate: Optional[float] = None
    purchase_rate: Optional[float] = None
    video_completion_rate: Optional[float] = None
    cost_per_view: Optional[float] = None
    view_through_rate: Optional[float] = None
    frequency: Optional[float] = None
    impression_share: Optional[float] = None
    top_of_page_rate: Optional[float] = None


class GoogleAdsSpecific(BaseModel):
    """Google Ads 特有信息"""
    quality_score_breakdown: Optional[Dict[str, str]] = None
    impression_share: Optional[float] = None
    top_of_page_rate: Optional[float] = None
    quality_score_tier: Optional[str] = None
    ad_strength: Optional[str] = None
    conversion_action_status: Optional[str] = None
    feed_quality_score: Optional[float] = None
    campaign_learning_status: Optional[str] = None


class AnalysisResult(BaseModel):
    """单条记录分析结果"""
    record_id: str
    record_type: str
    campaign_type: str
    objective: str
    diagnosis_summary: str
    risk_level: str
    primary_action: str
    primary_action_category: str
    matched_rules: List[MatchedRule]
    secondary_actions: List[str]
    metrics: Metrics
    google_ads_specific: Optional[GoogleAdsSpecific] = None


class RiskDistribution(BaseModel):
    """风险分布"""
    high: int
    medium: int
    low: int
    none: int


class ActionSummary(BaseModel):
    """动作汇总"""
    PAUSE: int = 0
    FIX_TRACKING: int = 0
    FIX_LANDING_PAGE: int = 0
    FIX_CHECKOUT: int = 0
    FIX_FEED: int = 0
    REPLACE_CREATIVE: int = 0
    OPTIMIZE_KEYWORDS: int = 0
    EXPAND_AUDIENCE: int = 0
    OBSERVE: int = 0
    SCALE: int = 0


class CategoryBreakdown(BaseModel):
    """类别分布"""
    click: Dict[str, str] = {"issues": 0, "primary_action": "none"}
    conversion: Dict[str, str] = {"issues": 0, "primary_action": "none"}
    cost: Dict[str, str] = {"issues": 0, "primary_action": "none"}
    quality: Dict[str, str] = {"issues": 0, "primary_action": "none"}
    creative: Dict[str, str] = {"issues": 0, "primary_action": "none"}


class CampaignTypeBreakdown(BaseModel):
    """广告类型分布"""
    SEARCH: Dict[str, int] = {"records": 0, "issues": 0}
    SHOPPING: Dict[str, int] = {"records": 0, "issues": 0}
    DISPLAY: Dict[str, int] = {"records": 0, "issues": 0}
    VIDEO: Dict[str, int] = {"records": 0, "issues": 0}
    PERFORMANCE_MAX: Dict[str, int] = {"records": 0, "issues": 0}


class AnalysisSummary(BaseModel):
    """分析汇总"""
    total_campaigns: int
    total_ad_groups: int
    total_ads: int
    records_analyzed: int
    risk_distribution: RiskDistribution
    action_summary: ActionSummary
    category_breakdown: CategoryBreakdown
    campaign_type_breakdown: CampaignTypeBreakdown
    top_issues: List[str]