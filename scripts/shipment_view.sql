-- shipment_view.sql - a narrow view for builders
CREATE VIEW builder_shipments AS
SELECT shipment_id, status, origin_depot, destination_depot, due_date
FROM shipments
WHERE due_date > CURRENT_DATE - INTERVAL '90 days';

CREATE ROLE builder_reader NOLOGIN;
GRANT SELECT ON builder_shipments TO builder_reader;
