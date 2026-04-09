"""数据模型包"""

from .input_models import GoogleAdsRecord, AnalysisRequest
from .output_models import AnalysisResult, AnalysisSummary, MatchedRule
from .rule_models import Rule, Condition

__all__ = [
    "GoogleAdsRecord",
    "AnalysisRequest",
    "AnalysisResult",
    "AnalysisSummary",
    "MatchedRule",
    "Rule",
    "Condition",
]