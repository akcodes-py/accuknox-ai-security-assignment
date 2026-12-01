#Student Scores ETL: fetch scores from my FastAPI /scores endpoint (100-student Kaggle CSV: akashdoss/simple-100-students-marks-dataset)
# Added blanks and "absent" by hand to test cleaning

import requests
import pandas as pd
import matplotlib.pyplot as plt

# Get the data
res = requests.get("http://127.0.0.1:8001/scores", timeout=10)
res.raise_for_status()
data = res.json()
print(len(data))

# Make a DataFrame
df = pd.DataFrame(data)

# Convert marks to numbers (bad values become NaN)
marks_cols = ["maths_marks", "science_marks", "english_marks",
              "social_studies_marks", "language_marks"]

for col in marks_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Count skipped marks
skips = df[marks_cols].isna().sum()
print(skips)
print("Total skipped:", skips.sum())

# Averages
subject_avg = df[marks_cols].mean()
class_avg = df[marks_cols].stack().mean()
print(subject_avg)
print("Class average:", round(class_avg, 2))

# Chart
subjects = ["Maths", "Science", "English", "Social", "Language"]
colors = ["#5A7D9A", "#3D8B8B", "#7A8B99", "#7986CB", "#6BA89A"]

bars = plt.barh(subjects, subject_avg, color=colors)
plt.bar_label(bars, fmt="%.1f", padding=3)
plt.axvline(class_avg, color="red", linestyle="--", label=f"Class avg ({class_avg:.1f})")
plt.xlim(0, 100)
plt.xlabel("Average Marks")
plt.title("Average Marks per Subject")
plt.legend()
plt.tight_layout()
plt.savefig("scores.png")
plt.show()