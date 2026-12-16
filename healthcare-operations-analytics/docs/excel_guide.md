# Excel analysis guide

Import `data/processed/appointments_clean.csv` using **Data → From Text/CSV**. Keep the raw source separate from the cleaned table.

Create PivotTables for:
1. Appointment weekday: distinct appointment count, sum of no_show, average of no_show.
2. Lead-time band: appointment count and average no_show; filter out negative lead times.
3. SMS received: appointment count and average no_show. Label this comparison observational.
4. Neighbourhood: appointment count and average no_show; filter to at least 100 appointments.

Format rate fields as percentages. Always show denominators with rates. Do not publish patient IDs or infer financial loss without appointment duration and cost data.
