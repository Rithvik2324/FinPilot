from pydantic import BaseModel, Field
from typing import List, Optional


class InputData(BaseModel):
    monthly_sales: Optional[float] = Field(default=None, ge=0)
    monthly_expenses: Optional[float] = Field(default=None, ge=0)
    receivables: Optional[float] = Field(default=None, ge=0)
    loan_emi: Optional[float] = Field(default=None, ge=0)
    cash_balance: Optional[float] = Field(default=None, ge=0)
    sales_3_months_ago: Optional[float] = Field(default=None, ge=0)
    expenses_3_months_ago: Optional[float] = Field(default=None, ge=0)


class CheckInputResponse(BaseModel):
    warnings: List[str]
    suggestions: List[str]


class LLMExplanationUI(BaseModel):
    summary: str
    key_drivers: List[str]
    immediate_actions: List[str]


class SurvivalAnalysis(BaseModel):
    cash_runway_months: float
    estimated_days_left: float
    monthly_loss: float
    break_even_sales_required: float


class PriorityAction(BaseModel):
    top_fix: str
    target_amount: float
    expected_impact: str


class FactorScore(BaseModel):
    name: str
    score: float
    weight: float


class PredictResponse(BaseModel):
    risk_score: int
    risk_level: str
    reasons: List[str]
    actions: List[str]
    scoring_method: str = "rule_based_v1"
    factor_scores: List[FactorScore] = []
    llm_explanation: Optional[str] = None
    llm_explanation_ui: LLMExplanationUI
    survival_analysis: Optional[SurvivalAnalysis] = None
    priority_action: Optional[PriorityAction] = None
