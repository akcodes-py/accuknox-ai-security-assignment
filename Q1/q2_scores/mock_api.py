import csv
from pathlib import Path
from fastapi import FastAPI

app = FastAPI()

csv_path = Path(__file__).with_name("Simple 100 Student Marks.csv")
with csv_path.open(newline="", encoding="utf-8") as f:
    students_data = list(csv.DictReader(f))


@app.get("/scores")
def get_scores():
    return students_data