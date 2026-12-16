# Power BI dashboard specification

## Page 1 — Clinic operations overview
Cards: Appointments, No-shows, No-show rate, SMS-received appointments.
Visuals: no-show trend by appointment month; appointment volume and no-show rate by weekday; slicers for month, age band and neighbourhood.

## Page 2 — Scheduling risk
Visuals: no-show rate by lead-time band; appointment volume by lead-time band; age-band comparison. Always show appointment counts alongside rates.

## Page 3 — Reminder and access patterns
Visuals: SMS received vs not received (rate and volume); neighbourhood matrix with minimum-volume filter. Label SMS results as observational association.

## Suggested DAX
```DAX
Appointments = DISTINCTCOUNT(healthcare_appointments[appointment_id])
No Shows = CALCULATE([Appointments], healthcare_appointments[no_show] = 1)
No-show Rate = DIVIDE([No Shows], [Appointments])
SMS Appointments = CALCULATE([Appointments], healthcare_appointments[sms_received] = 1)
```

Do not calculate lost revenue or idle clinician hours unless appointment duration and a defensible cost assumption are added and clearly disclosed.
