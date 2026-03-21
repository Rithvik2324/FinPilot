# FinPilot Data Collection Plan

## Goal

Collect real business operating data and real distress outcomes so FinPilot can later move from rule-based guidance to validated prediction.

## Minimum Dataset Per Business

- business_id
- sector
- business_age_months
- geography
- monthly_sales
- monthly_expenses
- receivables
- payables
- loan_emi
- total_outstanding_debt
- cash_balance
- inventory_value
- gst_filing_status
- bank_balance_trend
- daily or weekly history for at least 6 to 12 months

## Outcome Labels To Capture

Choose one or more real distress outcomes:
- EMI missed within next 90 days
- supplier payment delay beyond 60 days
- salary delay
- GST non-compliance event
- severe cash crunch event
- business closure or pause

Do not use vague labels like "bad business" or "high risk."

## Collection Cadence

- daily: sales and expenses
- weekly: receivables, collections, cash balance
- monthly: EMI, debt, taxes, payroll status
- outcome review: every month

## Data Quality Rules

- keep units consistent
- keep timestamps
- separate raw inputs from derived fields
- store missing values explicitly
- log corrections and backfills

## First Pilot

Start with 20 to 50 businesses and capture:
- 6 months of operational history
- 1 to 3 hard business outcomes
- notes from owners on what actions they actually took

## Compliance Basics

- consent from users
- privacy policy
- secure storage
- retention rules
- role-based access for financial records
