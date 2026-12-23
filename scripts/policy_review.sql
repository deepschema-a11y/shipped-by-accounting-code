-- policy_review.sql - policies whose condition is simply true
SELECT schemaname, tablename, policyname, roles, cmd, qual, with_check
FROM pg_policies
WHERE qual = 'true' OR with_check = 'true';
