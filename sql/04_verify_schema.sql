
-- Verify created schemas

SELECT schema_name
FROM information_schema.schemata
WHERE schema_name IN (
    'source_data',
    'target_data',
    'migration_audit'
);

-- Verify created tables

SELECT table_schema, table_name
FROM information_schema.tables
WHERE table_schema IN (
    'source_data',
    'target_data'
)
ORDER BY table_schema, table_name;
