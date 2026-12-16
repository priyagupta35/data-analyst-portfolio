# Excel analysis guide

Import `data/processed/customers_clean.csv` using **Data → From Text/CSV**.

Build PivotTables for:
1. Contract type: customer count, churned count, average churn.
2. Tenure band: customer count and average churn.
3. Payment method: customer count, average churn and sum of monthly_charge_exposure.
4. Internet service and tech support: customer count and average churn.

Format churn rate as a percentage and monthly charge exposure as currency. Always display customer counts beside rates. The dataset is a single snapshot; do not create a monthly churn trend from it.
