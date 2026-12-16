# Healthcare Appointment Operations Analytics

## Business problem
An outpatient clinic has a high rate of missed appointments. Missed visits disrupt schedules and can delay access for other patients. This project analyzes appointment-level patterns to identify operational risk segments and inform scheduling experiments.

## Dataset
**Medical Appointment No Shows** — 110,527 source rows from the public Kaggle dataset ([source](https://www.kaggle.com/datasets/joniarroba/noshowappointments)). Download KaggleV2-May-2016.csv and place it at data/raw/KaggleV2-May-2016.csv. Raw and row-level patient data are intentionally excluded from this repository.

## Stack
Python (pandas, NumPy, matplotlib), PostgreSQL, SQL, Excel and Power BI.

## Reproduce
1. Create a virtual environment and install requirements.txt.
2. Download the dataset and place it at the path above.
3. Run python src/prepare_data.py.
4. Run python src/analyze.py.
5. Load sql/schema.sql into PostgreSQL, then execute sql/analysis.sql.
6. Follow docs/dashboard_spec.md and use powerbi/measures.dax to build the report.

## Computed findings
The analysis retained **110,521 appointments** after excluding six records with invalid ages. There were no duplicate appointment IDs.

| KPI / segment | Result |
|---|---:|
| Overall no-show rate | **20.19%** |
| Show rate | 79.81% |
| Unique patients | 62,296 |
| Median booking lead time | 4 days |
| No-show rate, same-day / negative lead-time group | 4.66% |
| No-show rate, 31–60 days ahead | 34.15% |
| No-show rate, SMS received | 27.58% |
| No-show rate, no SMS recorded | 16.70% |

Longer booking lead times are associated with higher no-show rates in several bands. The SMS groups also differ, but SMS assignment is not randomized; this result does **not** show that SMS reminders increase no-shows. Patient mix, scheduling practices and other confounders may explain the difference.

### Charts
![No-show rate by booking lead time](outputs/no_show_by_lead_time.svg)

![No-show rate by weekday](outputs/no_show_by_weekday.svg)

### Output tables
- [KPI summary](outputs/kpi_summary.csv)
- [No-show rate by lead-time band](outputs/no_show_by_lead_time.csv)
- [No-show rate by weekday](outputs/no_show_by_weekday.csv)
- [SMS comparison](outputs/no_show_by_sms.csv)
- [Neighbourhood comparison (minimum 100 appointments)](outputs/no_show_by_neighbourhood_min100.csv)
- [Analysis notes and limitations](outputs/analysis_notes.md)

## KPI definitions
- **Appointments:** valid appointment rows after duplicate and age checks.
- **No-show rate:** appointments where source No-show is Yes, divided by valid appointments.
- **Lead time:** calendar-day difference between scheduled and appointment dates. Five negative lead-time records were flagged and retained; the published same-day/negative segment groups them with same-day bookings.
- **Missed-slot volume:** count of no-show appointments. Appointment duration and clinic capacity are not supplied, so lost hours or financial loss are not estimated.

## Data quality and limitations
Six records with ages outside 0–110 were excluded; five negative lead-time records were flagged. The dataset is historical and observational. It does not provide appointment duration, clinic capacity, visit urgency, cancellation timestamps, clinician schedules or patient-reported reasons. SMS receipt is not randomized, so comparisons are descriptive rather than causal. Neighbourhood rates should be interpreted with their appointment denominators. Do not expose patient-level records in published reports.

## Deliverables
- Reproducible Python cleaning, feature engineering and analysis.
- SQL schema and analysis queries.
- Power BI dashboard specification, Power Query template and DAX measures.
- Computed aggregate tables, charts and documented interpretation.


## Dashboard preview

Open the [interactive browser dashboard](dashboard/index.html) for a visual summary of the computed KPIs and segment comparisons. This is a lightweight HTML preview, not a native Power BI report. The repository also includes Power BI DAX measures, Power Query templates and dashboard specifications under `powerbi/` and `docs/`.
