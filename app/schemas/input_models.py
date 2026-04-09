"""输入数据模型"""

from typing import Optional, List
from pydantic import BaseModel, Field


class GoogleAdsRecord(BaseModel):
    """Google Ads 广告记录模型"""
    # 基础字段
    date: str
    account_id: str
    campaign_id: str
    ad_group_id: str
    ad_id: str
    campaign_name: str
    ad_group_name: str
    ad_name: str
    
    # 投放目标
    campaign_type: str = Field(..., description="SEARCH, SHOPPING, DISPLAY, VIDEO, PERFORMANCE_MAX")
    objective: str = Field(..., description="SALES, LEADS, TRAFFIC, AWARENESS, CONSIDERATION, APP_PROMOTION")
    
    # 花费与曝光
    spend: float
    impressions: int
    clicks: int
    interactions: int = 0
    conversions: float = 0.0
    conversion_value: float = 0.0
    
    # Search 专用
    quality_score: Optional[int] = None
    expected_ctr: Optional[str] = Field(None, description="BELOW_AVERAGE, AVERAGE, ABOVE_AVERAGE")
    ad_relevance: Optional[str] = None
    landing_page_exp: Optional[str] = None
    
    # Shopping 专用
    product_title: Optional[str] = None
    product_price: Optional[float] = None
    product_category: Optional[str] = None
    merchant_center_id: Optional[str] = None
    
    # Video 专用
    video_views: Optional[int] = None
    video_view_rate: Optional[float] = None
    video_quartile_25: Optional[int] = None
    video_quartile_50: Optional[int] = None
    video_quartile_75: Optional[int] = None
    video_quartile_100: Optional[int] = None
    
    # 转化相关
    landing_page_views: Optional[int] = None
    add_to_carts: Optional[int] = None
    begin_checkouts: Optional[int] = None
    purchases: Optional[int] = None
    leads: Optional[int] = None
    app_installs: Optional[int] = None
    in_app_actions: Optional[int] = None
    
    # 收益相关
    revenue: Optional[float] = None
    average_order_value: Optional[float] = None
    
    # 搜索词（Search）
    search_term: Optional[str] = None
    keyword: Optional[str] = None
    match_type: Optional[str] = Field(None, description="EXACT, PHRASE, BROAD")
    negative_keyword: Optional[bool] = False
    
    # 受众
    device: Optional[str] = None
    geo_target: Optional[str] = None
    audience_segment: Optional[str] = None
    
    # 历史基准
    historical_ctr_avg: Optional[float] = None
    historical_cpa_avg: Optional[float] = None
    historical_roas_avg: Optional[float] = None
    
    # 上下文标记
    days_running: int = 1
    target_cpa: Optional[float] = None
    target_roas: Optional[float] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "date": "2026-04-08",
                "account_id": "123-456-7890",
                "campaign_id": "c001",
                "ad_group_id": "ag001",
                "ad_id": "a001",
                "campaign_name": "Search Campaign",
                "ad_group_name": "High Value Keywords",
                "ad_name": "Ad Variant A",
                "campaign_type": "SEARCH",
                "objective": "SALES",
                "spend": 100.0,
                "impressions": 5000,
                "clicks": 40,
                "conversions": 2,
                "conversion_value": 300.0,
                "quality_score": 4,
                "days_running": 7
            }
        }


class AnalysisRequest(BaseModel):
    """分析请求模型"""
    account_id: str
    analysis_date: str
    target_cpa: Optional[float] = None
    target_roas: Optional[float] = None
    records: List[GoogleAdsRecord]