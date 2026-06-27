# ============================================================
# Assignment 3: Pandas for Data Analysis
# AI Engineer Foundation Program - Week 1
# ============================================================

import pandas as pd
import numpy as np

print("=" * 50)
print("   Pandas for Data Analysis")
print("=" * 50)

# ── 1. Load CSV ──────────────────────────────────────────────
print("\n[1] Loading Data from CSV")
df = pd.read_csv("../data/students.csv")
print(df.to_string(index=False))


# ── 2. Basic Info ────────────────────────────────────────────
print("\n[2] Dataset Info")
print(f"  Shape         : {df.shape}  ({df.shape[0]} rows, {df.shape[1]} columns)")
print(f"  Columns       : {list(df.columns)}")
print(f"  Missing values:\n{df.isnull().sum()}")
print(f"\nData types:\n{df.dtypes}")


# ── 3. Descriptive Statistics ────────────────────────────────
print("\n[3] Descriptive Statistics")
print(df.describe().round(2).to_string())


# ── 4. Data Filtering ────────────────────────────────────────
print("\n[4] Data Filtering")

high_achievers = df[df["Marks"] >= 90]
print("Students with Marks >= 90:")
print(high_achievers[["Name", "Marks"]].to_string(index=False))

low_attendance = df[df["Attendance"] < 75]
print("\nStudents with Attendance < 75%:")
print(low_attendance[["Name", "Attendance"]].to_string(index=False))


# ── 5. Adding New Columns ────────────────────────────────────
print("\n[5] Adding Computed Columns")

def get_grade(m):
    if m >= 90: return "A"
    elif m >= 80: return "B"
    elif m >= 70: return "C"
    elif m >= 60: return "D"
    else: return "F"

df["Grade"]  = df["Marks"].apply(get_grade)
df["Status"] = df["Marks"].apply(lambda m: "Pass" if m >= 50 else "Fail")
df["Marks_Normalized"] = ((df["Marks"] - df["Marks"].min()) /
                          (df["Marks"].max() - df["Marks"].min())).round(3)

print(df[["Name", "Marks", "Grade", "Status", "Marks_Normalized"]].to_string(index=False))


# ── 6. Sorting & Ranking ─────────────────────────────────────
print("\n[6] Sorted by Marks (Descending)")
df_sorted = df.sort_values("Marks", ascending=False).reset_index(drop=True)
df_sorted.index += 1
print(df_sorted[["Name", "Marks", "Grade"]].to_string())


# ── 7. GroupBy ───────────────────────────────────────────────
print("\n[7] GroupBy – Grade Distribution")
grade_group = df.groupby("Grade")["Marks"].agg(["count", "mean", "min", "max"]).round(2)
grade_group.columns = ["Count", "Mean", "Min", "Max"]
print(grade_group.to_string())


# ── 8. Export to CSV ─────────────────────────────────────────
output_path = "../outputs/students_analyzed.csv"
df_sorted.to_csv(output_path, index=False)
print(f"\n[8] Exported processed data to: {output_path}")

print("\n✅ Pandas assignment completed!")
