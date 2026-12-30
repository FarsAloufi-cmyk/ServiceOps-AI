"""Create 5,000 reproducible, fictional customer-support tickets.
Run with Python 3. No external libraries are needed.
Opening dates cover 2025. All names, scores and reasons are simulated.
First-response SLA targets: High 1h, Medium 4h, Low 8h.
Open tickets have no close time, resolution time or satisfaction score.
Re-running overwrites the generated CSV with the same seeded data.
"""
import csv
import random
import shutil
from pathlib import Path
from datetime import datetime, timedelta
random.seed(20261230)
source = Path(__file__).resolve()
if source.parent.name == "python":
    root = source.parent.parent
else:
    root = source.parent / "ServiceOps-AI"
for name in ("data", "sql", "python", "powerbi", "documentation"):
    (root / name).mkdir(parents=True, exist_ok=True)
destination = root / "python" / "data_processing.py"
if source != destination.resolve():
    shutil.copy2(source, destination)
fields = ["ticket_id", "opened_at", "closed_at", "category", "department", "agent", "channel", "priority", "status", "response_hours", "resolution_hours", "csat", "sla_target_hours", "sla_met", "delay_reason"]
categories = ["Delivery", "Returns & Refunds", "Payment", "Technical", "Other"]
teams = {"Delivery":"Logistics", "Returns & Refunds":"Returns", "Payment":"Billing", "Technical":"Technical", "Other":"General"}
targets = {"High":1, "Medium":4, "Low":8}
rows = []
for i in range(1, 5001):
    category = random.choices(categories, [38,27,19,11,5])[0]
    department = teams[category]
    agent = department + " " + str(random.randint(1, 5)).zfill(2)
    channel = random.choices(["Email", "Chat", "Phone", "Social"], [35,30,25,10])[0]
    priority = random.choices(["High", "Medium", "Low"], [20,55,25])[0]
    opened = datetime(2025, 1, 1) + timedelta(days=random.randrange(354), hours=random.choices(range(24), [1,1,1,1,1,2,3,5,7,8,8,7,7,7,7,8,8,7,5,4,3,2,1,1])[0], minutes=random.randrange(60))
    response = round(max(0.05, random.lognormvariate(0.2, 0.8)), 2)
    resolved = random.random() < 0.92
    duration = round(response + random.gammavariate(2, 3.4), 2) if resolved else None
    closed = opened + timedelta(hours=duration) if resolved else None
    # Satisfaction and delay reasons are simulated, not observed.
    score = None
    if resolved:
        mean_score = 4.4
        if response > targets[priority]:
            mean_score -= 0.5
        if duration > 12:
            mean_score -= 0.35
        score = max(1, min(5, round(random.gauss(mean_score, 0.75))))
    if not resolved:
        reason = "Pending"
    elif duration > 12:
        reason = "Waiting on customer" if channel == "Email" else "Complex issue"
    else:
        reason = "None"
    rows.append([
        f"T{i:05d}",
        opened.strftime("%Y-%m-%d %H:%M"),
        closed.strftime("%Y-%m-%d %H:%M") if closed else "",
        category, department, agent, channel, priority,
        "Resolved" if resolved else "Open",
        response, duration if duration is not None else "",
        score if score is not None else "",
        targets[priority], int(response <= targets[priority]), reason,
        ])
with (root / "data" / "support_tickets.csv").open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(fields)
    writer.writerows(rows)
print(f"Created {len(rows)} synthetic tickets in {root / 'data' / 'support_tickets.csv'}")
