
-- Target schema for migrated data

CREATE TABLE IF NOT EXISTS target_data.migrated_records (
    id SERIAL PRIMARY KEY,
    record_data JSONB NOT NULL,
    migrated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
