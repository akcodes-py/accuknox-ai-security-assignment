import csv
import os
import sqlite3

# Assumptions:
# - Data is from Kaggle (person-40.csv), 7 columns.
# - "0" in first name, last name or job title means missing, stored as NULL.
# - Invalid rows: wrong field count, bad id, empty user_id, invalid email.
# - Ignored rows: valid rows the database refused (duplicate id, user_id or email).

# start from a fresh file, so the UNIQUE on email is always in the table
if os.path.exists('user.db'):
    os.remove('user.db')


def clean_row(row):
    """Return a clean tuple for the database, or None if the row is invalid."""
    # short row (None value) or extra fields (None key)
    if None in row or None in row.values():
        return None

    row = {k: v.strip() for k, v in row.items()}

    # id must be a number
    if not row["Index"].isdigit():
        return None

    # user_id can't be empty
    if row["User Id"] == "":
        return None

    # lowercase the email and check basic user@domain.tld structure
    email = row["Email"].lower()
    parts = email.split("@")
    if (
        len(parts) != 2
        or not parts[0]
        or "." not in parts[1]
        or parts[1].startswith(".")
        or parts[1].endswith(".")
        or " " in email
    ):
        return None

    # "0" means missing, only for names and job title
    first = None if row["First Name"] == "0" else row["First Name"]
    last = None if row["Last Name"] == "0" else row["Last Name"]
    job = None if row["Job Title"] == "0" else row["Job Title"]

    return (int(row["Index"]), row["User Id"], first, last,
            row["Sex"], email, job)


conn = sqlite3.connect('user.db')
cursor = conn.cursor()

try:
    # Table Definition
    create_table = '''CREATE TABLE person(
                    id INTEGER PRIMARY KEY,
                    user_id TEXT NOT NULL UNIQUE,
                    first_name TEXT,
                    last_name TEXT,
                    sex TEXT,
                    email TEXT NOT NULL UNIQUE,
                    job_title TEXT);'''

    cursor.execute(create_table)

    contents = []
    read = 0
    invalid = 0

    with open('people-40.csv', newline='', encoding='utf-8-sig') as file:
        for row in csv.DictReader(file):
            read += 1
            cleaned = clean_row(row)

            if cleaned is None:
                invalid += 1
            else:
                contents.append(cleaned)

    insert_records = (
        "INSERT OR IGNORE INTO person "
        "(id, user_id, first_name, last_name, sex, email, job_title) "
        "VALUES(?, ?, ?, ?, ?, ?, ?)"
    )

    if contents:
        cursor.executemany(insert_records, contents)
        inserted = cursor.rowcount
    else:
        inserted = 0
    ignored = len(contents) - inserted

    conn.commit()

    select_all = "SELECT * FROM person"
    rows = cursor.execute(select_all).fetchall()

    for r in rows:
        print(r)

    print("Read:", read)
    print("Invalid (cleaning):", invalid)
    print("Ignored (duplicates):", ignored)
    print("Inserted:", inserted)

finally:
    # runs even if something fails above, so the connection always closes
    conn.close()