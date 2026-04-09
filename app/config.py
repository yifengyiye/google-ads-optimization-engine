"""配置管理模块"""

from typing import Optional
from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    """应用配置"""
    # 应用基本配置
    app_name: str = "Google Ads Optimization Engine"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # 规则配置
    rules_file: str = "app/rules/google_ads_rules.yaml"
    
    # 日志配置
    log_level: str = "INFO"
    
    # API配置
    api_prefix: str = "/api"
    
    # 样本量阈值配置
    sample_size_thresholds: dict = {
        "SEARCH": {
            "SALES": {"impressions": 1000, "clicks": 50, "conversions": 3, "days": 7},
            "LEADS": {"impressions": 500, "clicks": 20, "conversions": 3, "days": 7},
            "TRAFFIC": {"impressions": 1000, "clicks": 30, "days": 3},
        },
        "SHOPPING": {
            "SALES": {"impressions": 500, "clicks": 30, "conversions": 3, "days": 7},
        },
        "DISPLAY": {
            "AWARENESS": {"impressions": 5000, "days": 3},
            "CONSIDERATION": {"impressions": 2000, "clicks": 20, "days": 5},
        },
        "VIDEO": {
            "AWARENESS": {"video_views": 1000, "days": 3},
            "CONSIDERATION": {"video_views": 500, "clicks": 10, "days": 5},
        },
        "PERFORMANCE_MAX": {
            "SALES": {"impressions": 1000, "conversions": 5, "days": 14},
        },
    }
    
    # 动作优先级配置
    action_priority: dict = {
        "PAUSE": 1,
        "FIX_TRACKING": 2,
        "FIX_LANDING_PAGE": 3,
        "FIX_CHECKOUT": 4,
        "FIX_FEED": 5,
        "REPLACE_CREATIVE": 6,
        "OPTIMIZE_KEYWORDS": 7,
        "EXPAND_AUDIENCE": 8,
        "OBSERVE": 9,
        "SCALE": 10,
    }
    
    # 默认目标值
    default_target_cpa: float = 50.0
    default_target_roas: float = 3.0
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# 创建全局配置实例
settings = Settings()


def get_project_root() -> Path:
    """获取项目根目录"""
    return Path(__file__).resolve().parent.parent


def get_rules_file_path() -> Path:
    """获取规则文件路径"""
    return get_project_root() / settings.rules_file