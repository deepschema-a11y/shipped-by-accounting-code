-- client_policy.sql - a signed-in customer sees only their own shipments
CREATE POLICY client_reads_own ON client_shipments
  FOR SELECT TO authenticated
  USING (customer_id = (auth.jwt() -> 'app_metadata' ->> 'customer_id'));
