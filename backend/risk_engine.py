from typing import Dict, List, Tuple


def _clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, float(value)))


def _score_band(value: float, safe: float, warn: float, critical: float, invert: bool = False) -> float:
    """
    Convert a metric into a normalized risk contribution between 0 and 1.
    When invert=False, higher values are worse.
    When invert=True, lower values are worse.
    """
    current = float(value)

    if invert:
        if current >= safe:
            return 0.0
        if current <= critical:
            return 1.0
        span = max(safe - critical, 1e-9)
        return _clamp((safe - current) / span, 0.0, 1.0)

    if current <= safe:
        return 0.0
    if current >= critical:
        return 1.0
    span = max(critical - safe, 1e-9)
    return _clamp((current - safe) / span, 0.0, 1.0)


def _append_if_missing(items: List[str], value: str) -> None:
    if value and value not in items:
        items.append(value)


def score_financial_health(input_dict: Dict, features: Dict) -> Dict:
    """
    Deterministic and explainable financial health scoring.
    This does not claim predictive accuracy; it converts current financial stress
    indicators into a stable 0-100 health-risk signal.
    """
    monthly_sales = float(input_dict.get("monthly_sales") or 0.0)
    monthly_expenses = float(input_dict.get("monthly_expenses") or 0.0)
    receivables = float(input_dict.get("receivables") or 0.0)
    loan_emi = float(input_dict.get("loan_emi") or 0.0)
    cash_balance = float(input_dict.get("cash_balance") or 0.0)

    profit_margin = float(features.get("profit_margin") or 0.0)
    receivables_ratio = float(features.get("receivables_ratio") or 0.0)
    emi_ratio = float(features.get("emi_ratio") or 0.0)
    cash_buffer_months = float(features.get("cash_buffer_months") or 0.0)
    sales_growth_rate = float(features.get("sales_growth_rate") or 0.0)
    expense_growth_rate = float(features.get("expense_growth_rate") or 0.0)

    factor_scores: List[Tuple[str, float]] = [
        ("profit_margin", _score_band(profit_margin, safe=0.12, warn=0.06, critical=-0.05, invert=True)),
        ("receivables_ratio", _score_band(receivables_ratio, safe=0.20, warn=0.30, critical=0.50)),
        ("emi_ratio", _score_band(emi_ratio, safe=0.10, warn=0.22, critical=0.38)),
        ("cash_buffer_months", _score_band(cash_buffer_months, safe=2.0, warn=1.0, critical=0.25, invert=True)),
        ("sales_growth_rate", _score_band(sales_growth_rate, safe=0.03, warn=-0.05, critical=-0.25, invert=True)),
        ("expense_growth_rate", _score_band(expense_growth_rate, safe=0.05, warn=0.12, critical=0.25)),
    ]

    weights = {
        "profit_margin": 0.24,
        "receivables_ratio": 0.18,
        "emi_ratio": 0.18,
        "cash_buffer_months": 0.22,
        "sales_growth_rate": 0.10,
        "expense_growth_rate": 0.08,
    }

    weighted_risk = sum(score * weights[name] for name, score in factor_scores)
    risk_score = int(round(_clamp(weighted_risk, 0.0, 1.0) * 100))

    max_factor_score = max(score for _, score in factor_scores)

    if risk_score < 30 and max_factor_score < 0.95:
        risk_level = "LOW"
    elif risk_score < 60:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    reasons: List[str] = []
    actions: List[str] = []

    if profit_margin < 0.05:
        _append_if_missing(reasons, "Profit margin is too thin for the current cost structure")
        _append_if_missing(actions, "Review pricing, gross margin, and loss-making expenses immediately")

    if monthly_expenses > monthly_sales:
        _append_if_missing(reasons, "Monthly expenses are higher than monthly sales")
        _append_if_missing(actions, "Cut monthly expenses or increase sales until the business reaches break-even")

    if receivables_ratio > 0.35:
        _append_if_missing(reasons, "Too much money is stuck in pending customer payments")
        _append_if_missing(actions, "Tighten collections and reduce receivables days")

    if emi_ratio > 0.30:
        _append_if_missing(reasons, "Loan payments are taking too much of monthly sales")
        _append_if_missing(actions, "Renegotiate EMI burden or refinance expensive debt")

    if cash_buffer_months < 1.0:
        _append_if_missing(reasons, "Cash reserves are not enough to absorb even one month of pressure")
        _append_if_missing(actions, "Build at least one month of cash buffer as quickly as possible")

    if sales_growth_rate < -0.10:
        _append_if_missing(reasons, "Sales momentum is falling")
        _append_if_missing(actions, "Review customer retention, pricing, and new sales channels")

    if expense_growth_rate > 0.10:
        _append_if_missing(reasons, "Expenses are rising faster than the business can comfortably absorb")
        _append_if_missing(actions, "Audit operating costs and remove low-value spending")

    if not reasons:
        reasons.append("No major financial stress signal was triggered by the current inputs")
    if not actions:
        actions.append("Continue tracking sales, expenses, receivables, debt, and cash every week")

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "reasons": reasons[:4],
        "actions": actions[:4],
        "scoring_method": "rule_based_v1",
        "factor_scores": [
            {"name": name, "score": round(score, 4), "weight": weights[name]}
            for name, score in factor_scores
        ],
        "inputs_snapshot": {
            "monthly_sales": monthly_sales,
            "monthly_expenses": monthly_expenses,
            "receivables": receivables,
            "loan_emi": loan_emi,
            "cash_balance": cash_balance,
        },
    }
