
-- Step 2: Database Initialization

CREATE SCHEMA IF NOT EXISTS source_data;

CREATE SCHEMA IF NOT EXISTS target_data;

CREATE SCHEMA IF NOT EXISTS migration_audit;

SELECT schema_name
FROM information_schema.schemata
WHERE schema_name IN (
    'source_data',
    'target_data',
    'migration_audit'
);
