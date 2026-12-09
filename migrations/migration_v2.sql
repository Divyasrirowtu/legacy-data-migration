
-- Schema migration tracking

CREATE TABLE IF NOT EXISTS migration_audit.schema_versions (
    version INTEGER PRIMARY KEY,
    description TEXT NOT NULL,
    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
