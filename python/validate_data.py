"""Validate the published synthetic ticket snapshot without modifying it."""
import csv
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data" / "support_tickets.csv"
with path.open(encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))
assert len(rows) == len({r["ticket_id"] for r in rows}) == 5000
targets = {"High": 1, "Medium": 4, "Low": 8}
for row in rows:
    assert row["status"] in {"Open", "Resolved"}
    resolved = row["status"] == "Resolved"
    assert all(bool(row[k]) == resolved for k in ("closed_at", "resolution_hours", "csat"))
    response = float(row["response_hours"])
    assert response >= 0
    assert float(row["sla_target_hours"]) == targets[row["priority"]]
    assert int(row["sla_met"]) == int(response <= targets[row["priority"]])
    if resolved:
        assert row["closed_at"] >= row["opened_at"]
        assert float(row["resolution_hours"]) >= response
        assert 1 <= int(row["csat"]) <= 5
assert sum(r["status"] == "Open" for r in rows) == 395
assert sum(int(r["sla_met"]) for r in rows) == 4213
print("PASS: 5,000 unique tickets; status, SLA, ranges and time-order checks.")
