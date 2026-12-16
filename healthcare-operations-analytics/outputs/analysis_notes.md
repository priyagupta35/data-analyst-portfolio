# Healthcare operations analysis — computed results

- Source rows: 110,527; duplicate appointment IDs: 0.
- Six rows with age outside 0–110 were excluded; 110,521 rows retained.
- Five negative lead-time records were flagged and retained.
- Overall no-show rate: 20.19%; median lead time: 4 days.
- No-show rate by lead time: same-day/negative 4.66%; 1–3 days 22.88%; 4–7 days 25.20%; 8–14 days 30.47%; 15–30 days 32.59%; 31–60 days 34.15%; over 60 days 28.45%.
- SMS-received appointments had a 27.58% no-show rate versus 16.70% where SMS was not recorded. This is an observational association, not a causal effect.
- Saturday contains only 39 appointments; interpret its weekday rate cautiously.

## Limitations
Observational appointment data; no appointment duration, clinician schedules, urgency, cancellation timestamps or cost data. Do not claim idle hours or lost revenue. Negative lead-time records are flagged rather than silently dropped.
