-- rls_check.sql - tables in the public schema without row level security
SELECT n.nspname AS schema, c.relname AS table_name
FROM pg_class c
JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE c.relkind IN ('r', 'p')
  AND n.nspname = 'public'
  AND NOT c.relrowsecurity
ORDER BY 1, 2;
