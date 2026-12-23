-- shift_policies.sql - example for Supabase-style PostgreSQL
ALTER TABLE shift_requests ENABLE ROW LEVEL SECURITY;

CREATE POLICY driver_reads_own ON shift_requests
  FOR SELECT TO authenticated
  USING (driver_id = auth.uid());

CREATE POLICY driver_adds_own ON shift_requests
  FOR INSERT TO authenticated
  WITH CHECK (driver_id = auth.uid());

CREATE POLICY dispatcher_reads_depot ON shift_requests
  FOR SELECT TO authenticated
  USING (depot_id IN (SELECT depot_id FROM dispatchers
                      WHERE user_id = auth.uid()));
