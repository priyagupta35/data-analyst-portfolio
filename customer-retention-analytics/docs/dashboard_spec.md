# Power BI dashboard specification

## Page 1 — Retention overview
Cards: Customers, Churned customers, Churn rate, Monthly charge exposure.
Visuals: churn rate by contract type; churn trend is unavailable in this snapshot and must not be fabricated.

## Page 2 — Customer cohorts
Visuals: churn rate and customer count by tenure band; contract type by tenure band; slicers for senior-citizen status, partner and dependents.

## Page 3 — Product and billing signals
Visuals: churn by internet service and tech support; churn by payment method; monthly charge distribution by churn status.

## Suggested DAX
```DAX
Customers = DISTINCTCOUNT(subscription_customers[customer_id])
Churned Customers = CALCULATE([Customers], subscription_customers[churn] = 1)
Churn Rate = DIVIDE([Churned Customers], [Customers])
Monthly Charge Exposure = SUM(subscription_customers[monthly_charge_exposure])
Average Monthly Charge = AVERAGE(subscription_customers[monthly_charges])
```

Monthly charge exposure is the current monthly charges of churned customers in this dataset, not realized revenue loss or a forecast.
