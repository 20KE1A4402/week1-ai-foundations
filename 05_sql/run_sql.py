# ============================================================
# Assignment 5: SQL for AI Engineers - Python Runner
# Executes SQL queries using SQLite and exports results
# AI Engineer Foundation Program - Week 1
# ============================================================

import sqlite3
import pandas as pd
import os

print("=" * 50)
print("   SQL for AI Engineers")
print("=" * 50)

# Connect to SQLite (in-memory)
conn   = sqlite3.connect(":memory:")
cursor = conn.cursor()

# ── Create Tables ────────────────────────────────────────────
cursor.executescript("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, age INTEGER, subject TEXT,
        marks INTEGER, attendance INTEGER
    );
    CREATE TABLE courses (
        course_id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_name TEXT, instructor TEXT, credits INTEGER
    );
    CREATE TABLE enrollments (
        enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER, course_id INTEGER, enrolled_date TEXT
    );
""")

# ── Insert Data ──────────────────────────────────────────────
students_data = [
    ("Akash",  20, "Data Science", 91, 92),
    ("Priya",  21, "Data Science", 87, 88),
    ("Rahul",  20, "Data Science", 78, 75),
    ("Sneha",  22, "Data Science", 94, 98),
    ("Vikram", 21, "Data Science", 85, 80),
    ("Anjali", 20, "Data Science", 72, 70),
    ("Kiran",  22, "Data Science", 65, 68),
    ("Meena",  21, "Data Science", 88, 90),
    ("Arjun",  20, "Data Science", 55, 60),
    ("Divya",  21, "Data Science", 96, 95),
]
cursor.executemany(
    "INSERT INTO students (name,age,subject,marks,attendance) VALUES (?,?,?,?,?)",
    students_data
)

courses_data = [
    ("Python Programming", "Dr. Sharma",  4),
    ("Data Engineering",   "Prof. Reddy", 3),
    ("Machine Learning",   "Dr. Gupta",   4),
    ("SQL & Databases",    "Prof. Mehta", 3),
]
cursor.executemany(
    "INSERT INTO courses (course_name,instructor,credits) VALUES (?,?,?)",
    courses_data
)

enrollments_data = [
    (1,1,"2024-01-10"),(1,2,"2024-01-10"),(2,1,"2024-01-10"),
    (2,3,"2024-01-10"),(3,2,"2024-01-11"),(3,4,"2024-01-11"),
    (4,1,"2024-01-11"),(4,3,"2024-01-11"),(5,4,"2024-01-12"),
    (6,1,"2024-01-12"),(7,2,"2024-01-12"),(8,3,"2024-01-12"),
    (9,4,"2024-01-13"),(10,1,"2024-01-13"),
]
cursor.executemany(
    "INSERT INTO enrollments (student_id,course_id,enrolled_date) VALUES (?,?,?)",
    enrollments_data
)
conn.commit()


# ── Run Queries & Display ────────────────────────────────────

def run_query(label, sql):
    print(f"\n[Query] {label}")
    df = pd.read_sql_query(sql, conn)
    print(df.to_string(index=False))
    return df


run_query("All Students",
    "SELECT * FROM students ORDER BY marks DESC")

run_query("Students with Marks >= 90",
    "SELECT name, marks FROM students WHERE marks >= 90 ORDER BY marks DESC")

df_stats = run_query("Aggregate Statistics",
    """SELECT COUNT(*) AS total, MAX(marks) AS highest,
              MIN(marks) AS lowest, ROUND(AVG(marks),2) AS average
       FROM students""")

run_query("Grade Distribution",
    """SELECT
         CASE WHEN marks>=90 THEN 'A' WHEN marks>=80 THEN 'B'
              WHEN marks>=70 THEN 'C' WHEN marks>=60 THEN 'D' ELSE 'F'
         END AS grade, COUNT(*) AS count
       FROM students GROUP BY grade ORDER BY grade""")

df_full = run_query("Full Report with Grade & Status",
    """SELECT name, marks, attendance,
         CASE WHEN marks>=90 THEN 'A' WHEN marks>=80 THEN 'B'
              WHEN marks>=70 THEN 'C' WHEN marks>=60 THEN 'D' ELSE 'F'
         END AS grade,
         CASE WHEN marks>=50 THEN 'Pass' ELSE 'Fail' END AS status
       FROM students ORDER BY marks DESC""")

run_query("JOIN – Students & Courses",
    """SELECT s.name, c.course_name, c.instructor, e.enrolled_date
       FROM enrollments e
       JOIN students s ON e.student_id = s.id
       JOIN courses  c ON e.course_id  = c.course_id
       ORDER BY s.name""")

run_query("Students Above Average Marks",
    """SELECT name, marks FROM students
       WHERE marks > (SELECT AVG(marks) FROM students)
       ORDER BY marks DESC""")


# ── Export SQL Results to CSV ────────────────────────────────
os.makedirs("../outputs", exist_ok=True)
df_full.to_csv("../outputs/sql_student_report.csv", index=False)
print("\n[Export] SQL report saved to ../outputs/sql_student_report.csv")

conn.close()
print("\n✅ SQL assignment completed!")
