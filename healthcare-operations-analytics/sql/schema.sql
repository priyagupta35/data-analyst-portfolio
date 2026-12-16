CREATE TABLE IF NOT EXISTS healthcare_appointments (
    appointment_id BIGINT PRIMARY KEY,
    patient_id NUMERIC,
    gender VARCHAR(10),
    scheduled_at TIMESTAMPTZ,
    appointment_at TIMESTAMPTZ,
    age INTEGER,
    neighbourhood VARCHAR(120),
    scholarship SMALLINT,
    hypertension SMALLINT,
    diabetes SMALLINT,
    alcoholism SMALLINT,
    handicap_source_value SMALLINT,
    sms_received SMALLINT,
    no_show SMALLINT CHECK (no_show IN (0, 1)),
    lead_time_days INTEGER,
    appointment_weekday VARCHAR(12),
    scheduled_weekday VARCHAR(12),
    appointment_month VARCHAR(7),
    age_band VARCHAR(12),
    negative_lead_time BOOLEAN
);

CREATE INDEX IF NOT EXISTS idx_healthcare_appointment_date
    ON healthcare_appointments (appointment_at);
CREATE INDEX IF NOT EXISTS idx_healthcare_lead_time
    ON healthcare_appointments (lead_time_days);
