# Customer Retention and Churn Analytics

## Business problem
A subscription business needs to understand customer churn, identify customer segments with elevated attrition, and quantify recurring-charge exposure. This project uses customer-level service and billing data to support retention prioritization.

## Dataset
**IBM Telco Customer Churn** — 7,043 customer records ([Kaggle source](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)). Download WA_Fn-UseC_-Telco-Customer-Churn.csv and place it at data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv. Raw and row-level customer data are intentionally excluded from this repository.

## Stack
Python (pandas, NumPy, matplotlib), PostgreSQL, SQL, Excel and Power BI.

## Reproduce
1. Install requirements.txt in a virtual environment.
2. Download the dataset and put it at the path above.
3. Run python src/prepare_data.py.
4. Run python src/analyze.py.
5. Load sql/schema.sql, import the processed CSV, and execute sql/analysis.sql.
6. Build the report using docs/dashboard_spec.md and powerbi/measures.dax.

## Computed findings
All **7,043 customer records** were retained; no duplicate customer IDs were found. Eleven blank/unparseable TotalCharges values were retained as missing.

| KPI / segment | Result |
|---|---:|
| Overall churn rate | **26.54%** (1,869 customers) |
| Retained customers | 5,174 |
| Average monthly charge | $64.76 |
| Median tenure | 29 months |
| Month-to-month contract churn | **42.71%** |
| One-year contract churn | 11.27% |
| Two-year contract churn | 2.83% |
| Churn among 0–6 month customers | **52.94%** |
| Churn among 49–72 month customers | 9.51% |
| Electronic-check churn | 45.29% |
| Fiber-optic churn | 41.89% |
| Customers without tech support churn | 41.64% |

Month-to-month customers and customers in their first six months show substantially higher churn rates in this snapshot. These segments are useful candidates for further investigation and retention experiments; the data does not establish why they churn or prove that contract type, tenure or service features cause churn.

The sum of monthly charges for churned customers is **$139,130.85**. This is a one-month billing-exposure measure for the churned group, not annualized revenue loss, a forecast or a measure of realized financial impact.

### Charts
![Churn rate by contract type](outputs/churn_by_contract.svg)

![Churn rate by tenure band](outputs/churn_by_tenure.svg)

### Output tables
- [KPI summary](outputs/kpi_summary.csv)
- [Churn by contract](outputs/churn_by_contract.csv)
- [Churn by tenure band](outputs/churn_by_tenure.csv)
- [Churn by payment method](outputs/churn_by_payment_method.csv)
- [Churn by internet service](outputs/churn_by_internet_service.csv)
- [Churn by tech support](outputs/churn_by_tech_support.csv)
- [Analysis notes and limitations](outputs/analysis_notes.md)

## KPI definitions
- **Customers:** unique customer IDs after validation.
- **Churn rate:** churned customers / valid customers.
- **Monthly charge exposure at churn:** sum of monthly charges for churned customers. It is descriptive exposure, not realized or annual revenue loss.
- **Tenure:** customer tenure in months as supplied.
- **Average monthly charge:** arithmetic mean of the source MonthlyCharges field; it is not necessarily recognized revenue.

## Limitations
This is a historical, single-snapshot telecom dataset, not a longitudinal event log. Segment differences are associations, not causal effects. It lacks acquisition channel, support contacts, price-change history, competitor offers and intervention outcomes. Blank TotalCharges values remain missing rather than being imputed. Do not infer lifetime value or annual revenue loss without additional assumptions.

## Deliverables
- Data validation and feature engineering.
- SQL segmentation and churn exposure analysis.
- Power BI dashboard specification, Power Query template and DAX.
- Computed aggregate tables, charts and documented interpretation.


## Dashboard preview

Open the [interactive browser dashboard](dashboard/index.html) for a visual summary of the computed KPIs and segment comparisons. This is a lightweight HTML preview, not a native Power BI report. The repository also includes Power BI DAX measures, Power Query templates and dashboard specifications under `powerbi/` and `docs/`.
