# Customer Retention and Churn Analytics

## Business problem
A subscription business needs to understand customer churn, identify customer segments with elevated attrition, and quantify recurring-revenue exposure. This project uses customer-level service and billing data to support retention prioritization.

## Dataset
**IBM Telco Customer Churn** (7,043 customer records). Download the CSV from [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) and place it at `data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`. Do not commit raw customer data.

## Stack
Python (pandas, NumPy), PostgreSQL, SQL, Excel and Power BI.

## Reproduce
1. Install `requirements.txt` in a virtual environment.
2. Download the dataset and put it at the path above.
3. Run `python src/prepare_data.py`.
4. Load `sql/schema.sql`, import the processed CSV, and execute `sql/analysis.sql`.
5. Build the report using `docs/dashboard_spec.md`.

## Analysis questions
- What are churn rate and monthly recurring charge associated with churned customers?
- How do churn rates differ by tenure, contract, payment method and service bundle?
- Which segments combine high churn rate with meaningful customer volume?
- How much monthly charge is associated with churned accounts?
- Which retention experiments should be prioritized and evaluated?

## KPI definitions
- **Customers:** unique customer IDs.
- **Churn rate:** churned customers / valid customers.
- **Monthly charge exposure:** sum of monthly charges for churned customers. This is a descriptive exposure measure, not realized lost revenue.
- **Tenure:** customer tenure in months as supplied.
- **Average revenue per customer proxy:** average monthly charge; it is not necessarily recognized revenue.

## Limitations
This is a historical, single-snapshot telecom dataset, not a longitudinal SaaS event log. Churn associations do not establish causation. It lacks acquisition channel, customer support contacts, price-change history, competitor offers and intervention outcomes. Total charges may be blank for very new accounts; the cleaning script handles these as missing rather than imputing arbitrary values. Do not call monthly charge exposure "annual revenue loss" or infer lifetime value without additional assumptions.

## Deliverables
- Data validation and feature engineering.
- SQL segmentation and churn exposure analysis.
- Power BI dashboard specification and DAX.
- Evidence-based findings added after the dataset is processed.

## Current status
Project structure and analytical definitions are provided. No numerical findings are claimed until the source file is processed and outputs are checked.
