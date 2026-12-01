#Q1: fetch books from the Open Library API, store them in SQLite, display them.
 
# Assumptions:
# - Any topic is fine, so I searched "science fiction".
# - Fetched 20 books, timeout 10s.
# - Missing authors are stored as "Unknown"; books without a title are skipped.

import requests
import sqlite3
import sys
import pandas as pd

DB_FILE = "books.db"
API_URL = "https://openlibrary.org/search.json"

try:
    res = requests.get(
        API_URL,
        params={"q": "science fiction", "limit": 20, "fields": "title,author_name,first_publish_year"},
        timeout=10
    )
    res.raise_for_status()
    print(res.status_code)
    data = res.json()
    books = data["docs"]

    conn = sqlite3.connect(DB_FILE)
    try:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT,
                year INTEGER,
                UNIQUE(title, author)
            )
        """)

        for book in books:
            title = book.get("title")
            if not title:
                continue
            authors = book.get("author_name")
            author = authors[0] if authors else "Unknown"
            year = book.get("first_publish_year")
            cur.execute(
                "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
                (title, author, year)
            )

        conn.commit()

        df = pd.read_sql_query("SELECT id, title, author, year FROM books", conn)
        print(df.to_string(index=False))
        print("rows in db:", len(df))
    finally:
        conn.close()

except (requests.RequestException, KeyError, ValueError, sqlite3.Error) as e:
    print("Error:", e)
    sys.exit(1)