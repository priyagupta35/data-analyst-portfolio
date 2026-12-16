# Healthcare Appointment Operations Analytics

## Business problem
An outpatient clinic has a high rate of missed appointments. Missed visits waste clinical capacity, disrupt schedules and can delay access for other patients. This project analyzes appointment-level patterns to identify operational risk segments and practical scheduling interventions.

## Dataset
**Medical Appointment No Shows** (Kaggle; originally collected in Brazil; approximately 110k appointments). Download the CSV from [Kaggle](https://www.kaggle.com/datasets/joniarroba/noshowappointments) and place it at `data/raw/KaggleV2-May-2016.csv`. Do not commit raw patient-level data.

## Stack
Python (pandas, NumPy, matplotlib), PostgreSQL, SQL, Excel and Power BI.

## Reproduce
1. Create a virtual environment and install `requirements.txt`.
2. Download the dataset and place it at the path above.
3. Run `python src/prepare_data.py`.
4. Load `sql/schema.sql` into PostgreSQL, then run `sql/analysis.sql`.
5. Import `data/processed/appointments_clean.csv` into Excel or Power BI.
6. Follow `docs/dashboard_spec.md` for report pages and measures.

## Analysis questions
- What is the overall no-show rate, and how does it vary by weekday and appointment lead time?
- Are SMS reminders associated with different attendance outcomes? This is association, not proof of causality.
- Which age bands and neighbourhoods have higher no-show rates after checking sample sizes?
- How much scheduled capacity is associated with missed visits?
- Which operational interventions should be piloted and measured?

## KPI definitions
- **Appointments:** count of unique appointment IDs after duplicate checks.
- **No-shows:** appointments where the source `No-show` value is `Yes`.
- **No-show rate:** no-shows / valid appointments.
- **Lead time:** calendar days between scheduled date and appointment date; negative values are flagged and excluded from lead-time segmentation.
- **Missed-slot volume:** count of no-show appointments. Appointment duration is not supplied, so lost hours or financial loss must not be estimated without an explicit assumption.

## Data quality and interpretation
The dataset is historical and observational. It does not provide appointment duration, clinic capacity, visit urgency, cancellation timestamps, clinician schedules or patient-reported reasons. SMS receipt is not randomized; do not claim reminders cause attendance. The source's `Handcap` field is retained as supplied and should not be interpreted as a precise clinical measure. Patient IDs are identifiers, not demographic attributes. Avoid exposing patient-level records in published reports.

## Deliverables
- Reproducible cleaning and feature engineering script.
- SQL schema and analysis queries.
- Power BI dashboard specification and DAX measures.
- Evidence-based findings to be added only after running the analysis on the downloaded data.

## Current status
Project structure and analytical definitions are provided. No numerical findings are claimed until the source file is processed and outputs are checked.
