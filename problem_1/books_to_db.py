import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
DB_PATH = "books.db"


def fetch_books(query: str = "cybersecurity", limit: int = 8) -> list[tuple]:
    resp = requests.get(API_URL, params={"q": query, "limit": limit}, timeout=15)
    resp.raise_for_status()
    docs = resp.json().get("docs", [])

    books = []
    for item in docs:
        title = item.get("title")
        authors = item.get("author_name") or ["Unknown"]
        year = item.get("first_publish_year")
        if title:
            books.append((title, authors[0], year))
    return books


def save_and_show_books(books: list[tuple]) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                publication_year INTEGER,
                UNIQUE(title, author)
            )
        """)
        cur.executemany(
            "INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)",
            books,
        )
        conn.commit()

        rows = cur.execute(
            "SELECT title, author, publication_year FROM books ORDER BY publication_year DESC"
        ).fetchall()

    print(f"\n{'Title':<45} | {'Author':<25} | Year")
    print("-" * 82)
    for title, author, year in rows:
        print(f"{title[:44]:<45} | {author[:24]:<25} | {year or 'N/A'}")


if __name__ == "__main__":
    books = fetch_books()
    save_and_show_books(books)
