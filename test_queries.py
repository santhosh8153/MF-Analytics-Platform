
from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "bluestock_mf.db"
SQL_PATH = BASE_DIR / "sql" / "queries.sql"

print("SQL QUERY VERIFICATION")
print("-" * 40)

if not SQL_PATH.exists():
    raise FileNotFoundError(f"SQL file not found: {SQL_PATH}")

sql_content = SQL_PATH.read_text(encoding="utf-8")

# Split SQL statements safely
queries = [
    q.strip()
    for q in sql_content.split(";")
    if q.strip()
]

print(f"Total queries found: {len(queries)}")

with sqlite3.connect(DB_PATH) as conn:
    cursor = conn.cursor()

    for i, query in enumerate(queries, start=1):
        try:
            cursor.execute(query)
            rows = cursor.fetchall()

            print(f"\nQuery {i}: PASSED")
            print(f"Rows returned: {len(rows)}")

            for row in rows[:3]:
                print(row)

        except sqlite3.Error as error:
            print(f"\nQuery {i}: FAILED")
            print(error)

print("\nSQL QUERY VERIFICATION COMPLETED")
