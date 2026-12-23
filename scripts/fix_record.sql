-- fix_record.sql - preview, change one row, confirm, then commit
BEGIN;
SELECT id, status FROM shift_requests WHERE id = 4182;
UPDATE shift_requests SET status = 'cancelled' WHERE id = 4182;
SELECT id, status FROM shift_requests WHERE id = 4182;
ROLLBACK;  -- change to COMMIT once the preview is right
