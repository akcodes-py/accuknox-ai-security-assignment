# Assignment 1: Coding Tasks (Q1-1 to Q1-3)

Python scripts for the first three coding tasks. All dependencies are listed in `requirements.txt`.

## Setup

```bash
pip install -r requirements.txt
```

Q1-1: API Data Retrieval and SQLite Storage (q1_books/)
Fetches book records from the public Open Library API and stores them in a local SQLite database (books.db), handling deduplication on insert.

Bash
cd q1_books
python books.py


Q1-2: Student Scores API, Cleaning & Visualization (q2_scores/)
Uses the 100-student marks Kaggle dataset (akashdoss/simple-100-students-marks-dataset) with manual blanks and "absent" entries added to test data cleaning.

`mock_api.py`: Local FastAPI server exposing the /scores endpoint on port 8001.

`scores.py`: Fetches JSON from /scores, converts marks with pd.to_numeric(..., errors="coerce") to skip invalid entries, prints skipped counts plus subject/class averages, and saves the bar chart to `scores.png`.

Run in two separate terminals:

```bash
# Terminal 1: start the local API
cd q2_scores
python mock_api.py

# Terminal 2: fetch scores, compute averages, and generate scores.png
cd q2_scores
python scores.py
```

## Q1-3: CSV Import to SQLite (`q3_csv_import/`)
Reads user records from the CSV file, validates and cleans missing or malformed rows, and inserts clean records into a local SQLite database.

Run the import script from inside q3_csv_import/ to generate the SQLite table.

## Reference

Code patterns and information were adapted from GeeksforGeeks, Medium articles,
and official documentation (FastAPI, pandas, SQLite). All code was written and
debugged by me.
