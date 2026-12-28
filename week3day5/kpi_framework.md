# SaaS / Subscription KPI Framework (Telco Customer Churn Dataset)

## Business Objective
Reduce voluntary customer churn, stabilize Monthly Recurring Revenue (MRR), and shift customers from high-risk month-to-month plans toward longer-term commitments.

## KPI Definitions

| # | KPI Name | Formula | Type | Owner | Frequency | Target |
|---|----------|---------|------|-------|-----------|--------|
| 1 | **Customer Churn Rate** | `(Churned Customers ÷ Total Customers) × 100` | Lagging | Head of Retention / CS | Monthly | `< 20%` (reduce from baseline ~26.5%) |
| 2 | **Customer Retention Rate** | `((Total Customers - Churned Customers) ÷ Total Customers) × 100` | Lagging | Head of Customer Success | Monthly | `> 80%` |
| 3 | **Monthly Recurring Revenue (MRR)** | `SUM(MonthlyCharges)` for active customers | Lagging | VP of Finance / RevOps | Monthly | `+3%` MoM growth |
| 4 | **Average Revenue Per User (ARPU)** | `SUM(MonthlyCharges) ÷ Total Active Customers` | Lagging | Product & Pricing Lead | Monthly | `≥ $68` |
| 5 | **Revenue Churn Rate** | `(MRR of Churned Customers ÷ Total MRR) × 100` | Lagging | Finance / Billing Lead | Monthly | `< 22%` |
| 6 | **Month-to-Month Contract Share** | `(Month-to-Month Customers ÷ Total Customers) × 100` | Leading | Growth / Retention Lead | Weekly | `< 45%` |
| 7 | **Early-Tenure Customer Share (0–12 mo)** | `(Customers with Tenure ≤ 12 mo ÷ Total Customers) × 100` | Leading | Onboarding Manager | Monthly | `< 25%` (or improve 90-day retention) |
| 8 | **Add-On Service Adoption Rate** | `(Customers with TechSupport OR OnlineSecurity ÷ Total Customers) × 100` | Leading | Product Adoption Lead | Bi-weekly | `> 45%` |
| 9 | **Auto-Pay Adoption Rate** | `(Customers using Automatic Bank/Card Pay ÷ Total Customers) × 100` | Leading | Billing Operations | Monthly | `> 55%` |
| 10 | **Paperless Billing Share** | `(Paperless Billing Customers ÷ Total Customers) × 100` | Leading | Digital Ops / CX | Monthly | `> 65%` |

## Leading vs. Lagging Indicator Summary
- **Lagging Indicators (Outcome Metrics — KPIs 1 to 5):** Measure *what already happened* to revenue and customer counts. Useful for executive reporting, but too late to stop a customer who has already left.
- **Leading Indicators (Predictive / Actionable Metrics — KPIs 6 to 10):** Measure *behaviors and risk signals* that happen before churn. For example, a spike in **Month-to-Month Contract Share**, low **Add-On Service Adoption**, or reliance on manual payment methods (like Electronic Check instead of Auto-Pay) signals future churn risk.