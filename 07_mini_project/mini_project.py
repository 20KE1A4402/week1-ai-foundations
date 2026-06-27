# ============================================================
# Mini Project: Student Performance Analyzer
# Integrates: Python OOP + NumPy + Pandas + API + SQL + Git
# AI Engineer Foundation Program - Week 1
# ============================================================

import numpy as np
import pandas as pd
import sqlite3
import requests
import json
import os

print("=" * 55)
print("   MINI PROJECT: Student Performance Analyzer")
print("=" * 55)


# ── STEP 1: OOP – Student Class ──────────────────────────────
class Student:
    def __init__(self, name, age, marks_list):
        self.name       = name
        self.age        = age
        self.marks_list = marks_list   # list of marks per subject

    @property
    def average(self):
        return round(sum(self.marks_list) / len(self.marks_list), 2)

    @property
    def grade(self):
        avg = self.average
        if avg >= 90: return "A"
        elif avg >= 80: return "B"
        elif avg >= 70: return "C"
        elif avg >= 60: return "D"
        else: return "F"

    @property
    def status(self):
        return "Pass" if self.average >= 50 else "Fail"

    def summary(self):
        return {
            "Name"   : self.name,
            "Age"    : self.age,
            "Average": self.average,
            "Grade"  : self.grade,
            "Status" : self.status,
        }


# ── STEP 2: Create Student Data ──────────────────────────────
students_raw = [
    Student("Akash",  20, [91, 85, 88, 92, 87]),
    Student("Priya",  21, [87, 90, 82, 79, 93]),
    Student("Rahul",  20, [78, 72, 80, 75, 70]),
    Student("Sneha",  22, [94, 96, 91, 98, 95]),
    Student("Vikram", 21, [85, 80, 88, 83, 79]),
    Student("Anjali", 20, [72, 68, 75, 70, 65]),
    Student("Kiran",  22, [65, 60, 70, 62, 68]),
    Student("Meena",  21, [88, 92, 85, 90, 87]),
    Student("Arjun",  20, [55, 60, 52, 58, 50]),
    Student("Divya",  21, [96, 98, 94, 97, 99]),
]

print("\n[STEP 1 & 2] OOP – Student objects created")
for s in students_raw:
    d = s.summary()
    print(f"  {d['Name']:<8} | Avg: {d['Average']} | Grade: {d['Grade']} | {d['Status']}")


# ── STEP 3: NumPy Analysis ───────────────────────────────────
averages = np.array([s.average for s in students_raw])
print("\n[STEP 3] NumPy Statistical Analysis")
print(f"  Highest Average : {np.max(averages)}")
print(f"  Lowest Average  : {np.min(averages)}")
print(f"  Mean Average    : {np.mean(averages):.2f}")
print(f"  Std Deviation   : {np.std(averages):.2f}")
print(f"  Median          : {np.median(averages):.2f}")
above_avg = np.sum(averages > np.mean(averages))
print(f"  Students above avg: {above_avg} out of {len(averages)}")


# ── STEP 4: Pandas Data Analysis ────────────────────────────
print("\n[STEP 4] Pandas Data Processing")
records = [s.summary() for s in students_raw]
df = pd.DataFrame(records)
df["Rank"] = df["Average"].rank(ascending=False).astype(int)
df = df.sort_values("Average", ascending=False).reset_index(drop=True)
df.index += 1

print(df.to_string())


# ── STEP 5: API Call ─────────────────────────────────────────
print("\n[STEP 5] API – Fetching External Data")
try:
    response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=8)
    api_users = response.json()
    print(f"  API Status : {response.status_code} OK")
    print(f"  Users from API: {len(api_users)}")
    # Pair first 5 API users as "mentors"
    print("  Sample mentors (from API):")
    for u in api_users[:3]:
        print(f"    {u['name']} — {u['email']}")
except Exception as e:
    print(f"  API call skipped: {e}")


# ── STEP 6: SQL Storage & Query ──────────────────────────────
print("\n[STEP 6] SQL – Store & Query with SQLite")
conn   = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE performance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, age INTEGER,
        average REAL, grade TEXT, status TEXT, rank_ INTEGER
    )
""")

for s in students_raw:
    d = s.summary()
    rank = int(df[df["Name"] == d["Name"]]["Rank"].values[0])
    cursor.execute(
        "INSERT INTO performance (name,age,average,grade,status,rank_) VALUES (?,?,?,?,?,?)",
        (d["Name"], d["Age"], d["Average"], d["Grade"], d["Status"], rank)
    )
conn.commit()

cursor.execute("SELECT name, average, grade, status, rank_ FROM performance ORDER BY rank_")
rows = cursor.fetchall()
print(f"  {'Name':<8} | {'Avg':>5} | Grade | Status | Rank")
print("  " + "-" * 42)
for r in rows:
    print(f"  {r[0]:<8} | {r[1]:>5} | {r[2]:<5} | {r[3]:<6} | #{r[4]}")

cursor.execute("SELECT MAX(average), MIN(average), AVG(average) FROM performance")
mx, mn, av = cursor.fetchone()
print(f"\n  SQL → Max: {mx}, Min: {mn}, Avg: {av:.2f}")
conn.close()


# ── STEP 7: Export Results ───────────────────────────────────
os.makedirs("../outputs", exist_ok=True)
output_file = "../outputs/final_output.csv"
df.to_csv(output_file, index=False)
print(f"\n[STEP 7] Final results exported to: {output_file}")

print("\n" + "=" * 55)
print("   ✅ Mini Project Completed Successfully!")
print("=" * 55)
