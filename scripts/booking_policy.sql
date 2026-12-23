-- booking_policy.sql - the public may add a request and read nothing
ALTER TABLE bookings ENABLE ROW LEVEL SECURITY;

CREATE POLICY public_can_submit ON bookings
  FOR INSERT TO anon
  WITH CHECK (status = 'new');
