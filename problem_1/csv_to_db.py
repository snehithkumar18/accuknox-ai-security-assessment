import csv
import re
import sqlite3

CSV_PATH = "users.csv"
DB_PATH = "users.db"
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def import_users(csv_path: str, db_path: str) -> None:
    valid_rows = []
    skipped = 0

    with open(csv_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()

            if not name or not EMAIL_RE.match(email):
                skipped += 1
                continue
            valid_rows.append((name, email))

    with sqlite3.connect(db_path) as conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)
        cur.executemany(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            valid_rows,
        )
        conn.commit()
        total = cur.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    print(f"Processed {len(valid_rows)} valid rows ({skipped} skipped). Total in DB: {total}")


if __name__ == "__main__":
    import_users(CSV_PATH, DB_PATH)
