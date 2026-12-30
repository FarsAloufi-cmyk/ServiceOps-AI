-- ServiceOps AI: SQLite staging table and cleaned view.
-- Import the CSV as text into tickets_raw before querying tickets.
CREATE TABLE tickets_raw (
    ticket_id TEXT, opened_at TEXT, closed_at TEXT,
    category TEXT, department TEXT, agent TEXT, channel TEXT,
    priority TEXT, status TEXT, response_hours TEXT,
    resolution_hours TEXT, csat TEXT, sla_target_hours TEXT,
    sla_met TEXT, delay_reason TEXT
);

-- Empty optional values become NULL; durations remain decimal hours.
CREATE VIEW tickets AS
SELECT TRIM(ticket_id) AS ticket_id,
       TRIM(opened_at) AS opened_at,
       NULLIF(TRIM(closed_at), '') AS closed_at,
       TRIM(category) AS category, TRIM(department) AS department,
       TRIM(agent) AS agent, TRIM(channel) AS channel,
       TRIM(priority) AS priority, TRIM(status) AS status,
       CAST(NULLIF(TRIM(response_hours), '') AS REAL) AS response_hours,
       CAST(NULLIF(TRIM(resolution_hours), '') AS REAL) AS resolution_hours,
       CAST(NULLIF(TRIM(csat), '') AS INTEGER) AS csat,
       CAST(NULLIF(TRIM(sla_target_hours), '') AS REAL) AS sla_target_hours,
       CAST(NULLIF(TRIM(sla_met), '') AS INTEGER) AS sla_met,
       TRIM(delay_reason) AS delay_reason
FROM tickets_raw;
-- Validate numeric text before using new data: SQLite may cast invalid text to zero.
