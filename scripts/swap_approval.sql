-- swap_approval.sql - only a depot's dispatcher may change a swap's status
ALTER TABLE swaps ENABLE ROW LEVEL SECURITY;

CREATE POLICY dispatcher_approves ON swaps
  FOR UPDATE TO authenticated
  USING (depot_id IN (SELECT depot_id FROM dispatchers
                      WHERE user_id = auth.uid()))
  WITH CHECK (depot_id IN (SELECT depot_id FROM dispatchers
                           WHERE user_id = auth.uid()));
