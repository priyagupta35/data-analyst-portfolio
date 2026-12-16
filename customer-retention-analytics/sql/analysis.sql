-- Overall churn and monthly charge exposure
SELECT COUNT(DISTINCT customer_id) AS customers,
       SUM(churn) AS churned_customers,
       ROUND(100.0 * AVG(churn::numeric), 2) AS churn_pct,
       ROUND(SUM(monthly_charge_exposure), 2) AS monthly_charge_exposure
FROM subscription_customers;

-- Contract-level churn with denominators
SELECT contract_type, COUNT(*) AS customers,
       SUM(churn) AS churned_customers,
       ROUND(100.0 * AVG(churn::numeric), 2) AS churn_pct,
       ROUND(SUM(monthly_charge_exposure), 2) AS monthly_charge_exposure
FROM subscription_customers
GROUP BY contract_type
ORDER BY churn_pct DESC;

-- Tenure cohort analysis
SELECT tenure_band, COUNT(*) AS customers,
       SUM(churn) AS churned_customers,
       ROUND(100.0 * AVG(churn::numeric), 2) AS churn_pct
FROM subscription_customers
GROUP BY tenure_band
ORDER BY MIN(tenure);

-- Payment method analysis
SELECT payment_method, COUNT(*) AS customers,
       ROUND(100.0 * AVG(churn::numeric), 2) AS churn_pct,
       ROUND(SUM(monthly_charge_exposure), 2) AS monthly_charge_exposure
FROM subscription_customers
GROUP BY payment_method
ORDER BY churn_pct DESC;

-- Service adoption segments: internet service and support
SELECT internet_service, tech_support, COUNT(*) AS customers,
       ROUND(100.0 * AVG(churn::numeric), 2) AS churn_pct
FROM subscription_customers
GROUP BY internet_service, tech_support
HAVING COUNT(*) >= 50
ORDER BY churn_pct DESC;
