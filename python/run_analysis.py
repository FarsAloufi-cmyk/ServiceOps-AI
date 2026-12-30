"""Load synthetic tickets and print SQLite analysis summaries."""

import csv
import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sql_dir = root / "sql"
data_path = root / "data" / "support_tickets.csv"

# Use a fresh, temporary database; the source CSV is unchanged.
db = sqlite3.connect(":memory:")
db.executescript((sql_dir / "schema.sql").read_text(encoding="utf-8"))

with data_path.open(newline="", encoding="utf-8-sig") as source:
	reader = csv.reader(source)
	header = next(reader)
	columns = [row[1] for row in db.execute("PRAGMA table_info(tickets_raw)")]
	if header != columns:
		raise ValueError("CSV header does not match the staging table")
	placeholders = ", ".join("?" for _ in columns)
	db.executemany(f"INSERT INTO tickets_raw VALUES ({placeholders})", reader)

# Create analysis views and print each summary with column names.
db.executescript((sql_dir / "analysis.sql").read_text(encoding="utf-8"))
views = [
	"kpi_summary", "monthly_volume", "category_summary",
	"department_summary", "agent_summary", "delay_summary", "priority_summary",
]
for view in views:
	cursor = db.execute(f"SELECT * FROM {view}")
	print(f"\n--- {view} ---")
	print(" | ".join(column[0] for column in cursor.description))
	for row in cursor:
		print(" | ".join(str(value) for value in row))
db.close()