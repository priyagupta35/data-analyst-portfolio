-- Overall operating KPIs
SELECT COUNT(*) AS appointments,
       SUM(no_show) AS no_shows,
       ROUND(100.0 * SUM(no_show) / NULLIF(COUNT(*), 0), 2) AS no_show_pct
FROM healthcare_appointments;

-- Attendance by lead-time segment; exclude negative lead times.
SELECT CASE
         WHEN lead_time_days = 0 THEN 'Same day'
         WHEN lead_time_days BETWEEN 1 AND 3 THEN '1-3 days'
         WHEN lead_time_days BETWEEN 4 AND 7 THEN '4-7 days'
         WHEN lead_time_days BETWEEN 8 AND 14 THEN '8-14 days'
         WHEN lead_time_days BETWEEN 15 AND 30 THEN '15-30 days'
         WHEN lead_time_days BETWEEN 31 AND 60 THEN '31-60 days'
         ELSE 'Over 60 days'
       END AS lead_time_band,
       COUNT(*) AS appointments,
       SUM(no_show) AS no_shows,
       ROUND(100.0 * AVG(no_show::numeric), 2) AS no_show_pct
FROM healthcare_appointments
WHERE lead_time_days >= 0
GROUP BY 1
ORDER BY MIN(lead_time_days);

-- Weekday pattern with denominator shown.
SELECT appointment_weekday, COUNT(*) AS appointments,
       SUM(no_show) AS no_shows,
       ROUND(100.0 * AVG(no_show::numeric), 2) AS no_show_pct
FROM healthcare_appointments
GROUP BY appointment_weekday
ORDER BY appointments DESC;

-- SMS association, not causal effect.
SELECT sms_received, COUNT(*) AS appointments,
       ROUND(100.0 * AVG(no_show::numeric), 2) AS no_show_pct
FROM healthcare_appointments
GROUP BY sms_received
ORDER BY sms_received;

-- Neighbourhoods with a minimum denominator to reduce small-sample noise.
SELECT neighbourhood, COUNT(*) AS appointments,
       SUM(no_show) AS no_shows,
       ROUND(100.0 * AVG(no_show::numeric), 2) AS no_show_pct
FROM healthcare_appointments
GROUP BY neighbourhood
HAVING COUNT(*) >= 100
ORDER BY no_show_pct DESC;
