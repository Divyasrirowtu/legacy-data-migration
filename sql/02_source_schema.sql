
-- Source schema for legacy data

CREATE TABLE IF NOT EXISTS source_data.legacy_records (
    id SERIAL PRIMARY KEY,
    record_data JSONB NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
