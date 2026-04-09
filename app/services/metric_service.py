"""指标计算服务"""

from typing import Optional, Dict
from app.schemas.input_models import GoogleAdsRecord
from app.schemas.output_models import Metrics, GoogleAdsSpecific
from app.config import settings


class GoogleAdsMetricService:
    """Google Ads 指标计算服务"""
    
    @staticmethod
    def _safe_divide(numerator: float, denominator: float) -> Optional[float]:
        """安全除法，避免除零错误"""
        if denominator == 0:
            return None
        return numerator / denominator
    
    def compute_metrics(self, record: GoogleAdsRecord) -> Metrics:
        """计算核心指标"""
        # 点击层指标
        ctr = self._safe_divide(record.clicks, record.impressions)
        cpc = self._safe_divide(record.spend, record.clicks)
        cpm = self._safe_divide(record.spend, record.impressions) * 1000 if record.impressions > 0 else None
        
        # 转化层指标
        cpa = self._safe_divide(record.spend, record.conversions) if record.conversions > 0 else None
        roas = self._safe_divide(record.conversion_value, record.spend) if record.spend > 0 else None
        cvr = self._safe_divide(record.conversions, record.clicks) if record.clicks > 0 else None
        
        # 漏斗层指标
        lpv_rate = None
        add_to_cart_rate = None
        checkout_rate = None
        purchase_rate = None
        
        if record.landing_page_views is not None and record.clicks > 0:
            lpv_rate = self._safe_divide(record.landing_page_views, record.clicks)
        
        if record.add_to_carts is not None and record.landing_page_views is not None and record.landing_page_views > 0:
            add_to_cart_rate = self._safe_divide(record.add_to_carts, record.landing_page_views)
        
        if record.begin_checkouts is not None and record.add_to_carts is not None and record.add_to_carts > 0:
            checkout_rate = self._safe_divide(record.begin_checkouts, record.add_to_carts)
        
        if record.purchases is not None and record.begin_checkouts is not None and record.begin_checkouts > 0:
            purchase_rate = self._safe_divide(record.purchases, record.begin_checkouts)
        
        # Video专用指标
        video_completion_rate = None
        cost_per_view = None
        view_through_rate = None
        
        if record.video_quartile_100 is not None and record.video_views is not None and record.video_views > 0:
            video_completion_rate = self._safe_divide(record.video_quartile_100, record.video_views)
        
        if record.spend > 0 and record.video_views is not None and record.video_views > 0:
            cost_per_view = self._safe_divide(record.spend, record.video_views)
        
        if record.video_views is not None and record.impressions > 0:
            view_through_rate = self._safe_divide(record.video_views, record.impressions)
        
        # 频次指标
        frequency = None
        
        # 返回计算的指标
        return Metrics(
            ctr=ctr,
            cpc=cpc,
            cpm=cpm,
            cpa=cpa,
            roas=roas,
            cvr=cvr,
            lpv_rate=lpv_rate,
            add_to_cart_rate=add_to_cart_rate,
            checkout_rate=checkout_rate,
            purchase_rate=purchase_rate,
            video_completion_rate=video_completion_rate,
            cost_per_view=cost_per_view,
            view_through_rate=view_through_rate,
            frequency=frequency
        )
    
    def compute_search_metrics(self, record: GoogleAdsRecord, metrics: Metrics) -> Dict[str, any]:
        """计算Search专用指标"""
        result = {}
        
        if record.quality_score is not None:
            result["quality_score_weighted"] = record.quality_score * record.impressions
        
        # 假设lost_impressions可从其他地方获取，这里简化处理
        lost_impressions = 0
        result["impression_share"] = self._safe_divide(record.impressions, record.impressions + lost_impressions)
        
        # 假设top_impressions可从其他地方获取，这里简化处理
        top_impressions = 0
        result["top_of_page_rate"] = self._safe_divide(top_impressions, record.impressions)
        
        return result
    
    def compute_shopping_metrics(self, record: GoogleAdsRecord) -> Dict[str, any]:
        """计算Shopping专用指标"""
        result = {}
        # 假设product_clicks和product_impressions可从其他地方获取
        product_clicks = 0
        product_impressions = 0
        result["product_click_rate"] = self._safe_divide(product_clicks, product_impressions)
        
        # 假设approved_products和total_products可从其他地方获取
        approved_products = 0
        total_products = 0
        result["feed_approval_rate"] = self._safe_divide(approved_products, total_products)
        
        return result
    
    def compute_video_metrics(self, record: GoogleAdsRecord) -> Dict[str, any]:
        """计算Video专用指标"""
        result = {}
        
        # 已在compute_metrics中计算了video_completion_rate等基础指标
        # 这里可以添加更多视频专用指标
        
        return result
    
    def is_sample_size_ok(self, record: GoogleAdsRecord) -> bool:
        """判断样本量是否足够"""
        thresholds = settings.sample_size_thresholds.get(record.campaign_type, {})
        objective_thresholds = thresholds.get(record.objective, {})
        
        # 检查曝光量
        if "impressions" in objective_thresholds and record.impressions < objective_thresholds["impressions"]:
            return False
        
        # 检查点击量
        if "clicks" in objective_thresholds and record.clicks < objective_thresholds["clicks"]:
            return False
        
        # 检查转化量
        if "conversions" in objective_thresholds and record.conversions < objective_thresholds["conversions"]:
            return False
        
        # 检查运行天数
        if "days" in objective_thresholds and record.days_running < objective_thresholds["days"]:
            return False
        
        # Video特殊处理
        if record.campaign_type == "VIDEO" and "video_views" in objective_thresholds:
            if record.video_views is None or record.video_views < objective_thresholds["video_views"]:
                return False
        
        return True
    
    def get_quality_score_tier(self, quality_score: Optional[int]) -> Optional[str]:
        """获取质量得分等级"""
        if quality_score is None:
            return None
        if quality_score <= 3:
            return "low"
        elif quality_score <= 6:
            return "medium"
        else:
            return "high"
    
    def get_google_ads_specific(self, record: GoogleAdsRecord) -> Optional[GoogleAdsSpecific]:
        """获取Google Ads特有信息"""
        if record.campaign_type == "SEARCH" and record.quality_score is not None:
            quality_score_breakdown = {
                "expected_ctr": record.expected_ctr or "UNKNOWN",
                "ad_relevance": record.ad_relevance or "UNKNOWN",
                "landing_page_exp": record.landing_page_exp or "UNKNOWN"
            }
            
            return GoogleAdsSpecific(
                quality_score_breakdown=quality_score_breakdown,
                quality_score_tier=self.get_quality_score_tier(record.quality_score)
            )
        
        return None
    
    def get_context_tags(self, record: GoogleAdsRecord, metrics: Metrics) -> Dict[str, bool]:
        """获取上下文标记"""
        tags = {
            "is_cold_traffic": record.days_running <= 7,
            "is_retargeting": "remarketing" in record.campaign_name.lower() or "retargeting" in record.campaign_name.lower(),
            "sample_size_ok": self.is_sample_size_ok(record),
            "is_learning_phase": record.days_running <= 7 or record.conversions < 50,
            "is_high_aov_product": record.average_order_value is not None and record.average_order_value > 100,
            "is_budget_limited": False,  # 需要更多信息判断
            "is_eligible_for_search_impression_share": record.campaign_type == "SEARCH"
        }
        
        return tags