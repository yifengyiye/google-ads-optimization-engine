"""规则配置模型"""

from typing import List, Optional, Any
from pydantic import BaseModel


class Condition(BaseModel):
    """规则条件模型"""
    field: str
    operator: str
    value: Optional[Any] = None
    value_ref: Optional[str] = None
    multiplier: Optional[float] = None


class Rule(BaseModel):
    """规则模型"""
    id: str
    name: str
    enabled: bool
    level: str
    campaign_type: Optional[str] = None
    objective: Optional[str] = None
    category: str
    severity: str
    action_type: str
    conditions: List[Condition]
    recommendation: str
    rationale: str
    priority_score: int
    tags: List[str]