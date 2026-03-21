import unittest

from fastapi.testclient import TestClient

from main import app
from risk_engine import score_financial_health
from utils.feature_engineering import compute_features


class RuleEngineTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_strong_business_scores_low(self):
        payload = {
            "monthly_sales": 500000,
            "monthly_expenses": 350000,
            "receivables": 50000,
            "loan_emi": 20000,
            "cash_balance": 700000,
            "sales_3_months_ago": 450000,
            "expenses_3_months_ago": 340000,
        }
        features = compute_features(payload)
        result = score_financial_health(payload, features)
        self.assertLess(result["risk_score"], 30)
        self.assertEqual(result["risk_level"], "LOW")

    def test_stressed_business_scores_high(self):
        payload = {
            "monthly_sales": 300000,
            "monthly_expenses": 340000,
            "receivables": 160000,
            "loan_emi": 110000,
            "cash_balance": 40000,
            "sales_3_months_ago": 390000,
            "expenses_3_months_ago": 260000,
        }
        features = compute_features(payload)
        result = score_financial_health(payload, features)
        self.assertGreaterEqual(result["risk_score"], 60)
        self.assertEqual(result["risk_level"], "HIGH")

    def test_predict_returns_scoring_method(self):
        response = self.client.post(
            "/predict",
            json={
                "monthly_sales": 400000,
                "monthly_expenses": 310000,
                "receivables": 120000,
                "loan_emi": 40000,
                "cash_balance": 150000,
            },
        )
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["scoring_method"], "rule_based_v1")
        self.assertIn("factor_scores", payload)


if __name__ == "__main__":
    unittest.main()
