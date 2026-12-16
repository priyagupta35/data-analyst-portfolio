CREATE TABLE IF NOT EXISTS subscription_customers (
    customer_id VARCHAR(32) PRIMARY KEY,
    gender VARCHAR(20),
    senior_citizen SMALLINT,
    partner VARCHAR(5),
    dependents VARCHAR(5),
    tenure INTEGER,
    phone_service VARCHAR(20),
    multiple_lines VARCHAR(30),
    internet_service VARCHAR(30),
    online_security VARCHAR(30),
    online_backup VARCHAR(30),
    device_protection VARCHAR(30),
    tech_support VARCHAR(30),
    streaming_tv VARCHAR(30),
    streaming_movies VARCHAR(30),
    contract_type VARCHAR(30),
    paperless_billing VARCHAR(5),
    payment_method VARCHAR(60),
    monthly_charges NUMERIC(10,2),
    total_charges NUMERIC(12,2),
    churn SMALLINT CHECK (churn IN (0, 1)),
    tenure_band VARCHAR(20),
    monthly_charge_exposure NUMERIC(10,2),
    total_charges_missing BOOLEAN
);

CREATE INDEX IF NOT EXISTS idx_subscription_contract
    ON subscription_customers (contract_type);
CREATE INDEX IF NOT EXISTS idx_subscription_tenure
    ON subscription_customers (tenure);
