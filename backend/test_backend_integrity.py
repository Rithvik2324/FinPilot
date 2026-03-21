from fastapi.testclient import TestClient

from main import app
from risk_engine import score_financial_health
from utils.feature_engineering import compute_features


client = TestClient(app)


def test_negative_inputs_are_rejected():
    response = client.post(
        "/predict",
        json={
            "monthly_sales": -1000,
            "monthly_expenses": 500,
            "receivables": 100,
            "loan_emi": 50,
            "cash_balance": 200,
        },
    )
    assert response.status_code == 422


def test_zero_sales_returns_insufficient_data():
    response = client.post(
        "/predict",
        json={
            "monthly_sales": 0,
            "monthly_expenses": 500,
            "receivables": 100,
            "loan_emi": 50,
            "cash_balance": 200,
        },
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["risk_level"] == "INSUFFICIENT DATA"
    assert payload["reasons"] == ["monthly_sales must be greater than 0"]


def test_risk_classification_uses_model_threshold():
    payload = {
        "monthly_sales": 300000,
        "monthly_expenses": 340000,
        "receivables": 160000,
        "loan_emi": 110000,
        "cash_balance": 40000,
        "sales_3_months_ago": 390000,
        "expenses_3_months_ago": 260000,
    }
    result = score_financial_health(payload, compute_features(payload))
    assert result["scoring_method"] == "rule_based_v1"
    assert result["risk_level"] == "HIGH"
