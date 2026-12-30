-- ServiceOps AI: analytical views for SQLite
-- Run after schema.sql and CSV loading. All data is synthetic.

-- Response SLA uses the response target, not a resolution target.
CREATE VIEW kpi_summary AS
SELECT COUNT(*) AS total_tickets,
SUM(CASE WHEN status = 'Open' THEN 1 ELSE 0 END) AS open_tickets,
SUM(CASE WHEN status = 'Resolved' THEN 1 ELSE 0 END) AS resolved_tickets,
ROUND(AVG(response_hours), 2) AS avg_response_hours,
ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours,
ROUND(AVG(csat), 2) AS avg_csat,
ROUND(100.0 * AVG(sla_met), 2) AS response_sla_pct
FROM tickets;

-- Opened volume by Gregorian calendar month from ISO timestamps.
CREATE VIEW monthly_volume AS
SELECT SUBSTR(opened_at, 1, 7) AS year_month, COUNT(*) AS tickets
FROM tickets GROUP BY year_month ORDER BY year_month;

-- Service mix and response SLA by category.
CREATE VIEW category_summary AS
SELECT category, COUNT(*) AS tickets,
ROUND(100.0 * AVG(sla_met), 2) AS response_sla_pct,
ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours
FROM tickets GROUP BY category;

-- Operational comparison by department.
CREATE VIEW department_summary AS
SELECT department, COUNT(*) AS tickets,
ROUND(100.0 * AVG(sla_met), 2) AS response_sla_pct,
ROUND(AVG(response_hours), 2) AS avg_response_hours,
ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours,
ROUND(AVG(csat), 2) AS avg_csat
FROM tickets GROUP BY department;

-- Recorded reasons only; None means no reason was recorded.
CREATE VIEW delay_summary AS
SELECT delay_reason, COUNT(*) AS tickets
FROM tickets WHERE delay_reason <> 'None'
GROUP BY delay_reason;

-- Agent metrics are descriptive, not a performance ranking.
CREATE VIEW agent_summary AS
SELECT agent, COUNT(*) AS tickets,
ROUND(100.0 * AVG(sla_met), 2) AS response_sla_pct,
ROUND(AVG(csat), 2) AS avg_csat
FROM tickets GROUP BY agent;

-- First-response SLA by priority (targets differ by priority).
CREATE VIEW priority_summary AS
SELECT priority, COUNT(*) AS tickets, SUM(sla_met) AS met_tickets,
       COUNT(*) - SUM(sla_met) AS missed_tickets,
       ROUND(100.0 * AVG(sla_met), 2) AS response_sla_pct
FROM tickets GROUP BY priority;
