# Week 1 AI Foundations Assignment

> **AI Engineer Foundation Program** – Week 1 Assignment  
> Python, Data Engineering & AI Foundations

---

## Overview

This repository contains a complete Week 1 assignment submission demonstrating hands-on skills across Python OOP, NumPy, Pandas, REST APIs, SQL, and Git/GitHub. The mini-project builds an **AI Course Performance Dashboard** that analyses learner scores from a CSV file through five integrated phases.

---

## Folder Structure

```
week1-ai-foundations/
│
├── 01_python_oop/
│   └── python_oop.py          # Python basics + OOP (classes, inheritance)
│
├── 02_numpy/
│   └── numpy_computing.py     # NumPy arrays, stats, matrix operations
│
├── 03_pandas/
│   └── pandas_analysis.py     # Pandas data loading, filtering, groupby, export
│
├── 04_api_data_collection/
│   └── api_collection.py      # REST API calls, JSON/CSV output
│
├── 05_sql/
│   ├── student_queries.sql    # Raw SQL file (DDL + DML + queries)
│   └── run_sql.py             # Python SQLite runner for SQL assignment
│
├── 06_git_basics/
│   └── git_commands.py        # Git command reference used in this project
│
├── 07_mini_project/
│   └── mini_project.py        # Full integration: OOP+NumPy+Pandas+API+SQL
│
├── data/
│   └── students.csv           # Input dataset (10 students)
│
├── outputs/
│   ├── students_analyzed.csv  # Pandas output
│   ├── sql_student_report.csv # SQL query output
│   ├── final_output.csv       # Mini project final ranked output
│   ├── api_users.json         # API users output
│   └── api_posts.csv          # API posts output
│
├── screenshots/               # Add your own screenshots here
├── .gitignore
├── PROJECT_REPORT.md          # Full project report
└── README.md                  # This file
```

---

## Topics Covered

| # | Topic | File |
|---|-------|------|
| 1 | Python Programming & OOP | `01_python_oop/python_oop.py` |
| 2 | NumPy for Scientific Computing | `02_numpy/numpy_computing.py` |
| 3 | Pandas for Data Analysis | `03_pandas/pandas_analysis.py` |
| 4 | APIs & Data Collection | `04_api_data_collection/api_collection.py` |
| 5 | SQL for AI Engineers | `05_sql/student_queries.sql` + `run_sql.py` |
| 6 | Git & Open Source Development | `06_git_basics/git_commands.py` |
| 7 | Mini Project | `07_mini_project/mini_project.py` |

---

## Installation

```bash
pip install numpy pandas requests
```

## How to Run

```bash
python 01_python_oop/python_oop.py
python 02_numpy/numpy_computing.py
python 03_pandas/pandas_analysis.py
python 04_api_data_collection/api_collection.py
python 05_sql/run_sql.py
python 07_mini_project/mini_project.py
```

---

## Mini Project: Student Performance Analyzer

Integrates all Week 1 topics to analyze student performance data.

**Sample Output:**

| Rank | Name | Average | Grade | Status |
|------|------|---------|-------|--------|
| 1 | Divya | 96.8 | A | Pass |
| 2 | Sneha | 94.8 | A | Pass |
| 3 | Akash | 88.6 | B | Pass |

See `PROJECT_REPORT.md` for the full report.


---

## Technologies Used

| Tool       | Purpose                              |
|------------|--------------------------------------|
| Python 3   | Core language                        |
| NumPy      | Statistical and array computing      |
| Pandas     | Data loading, enrichment, export     |
| Requests   | REST API calls                       |
| SQLite3    | Embedded relational database         |
| Git/GitHub | Version control & repository hosting |

---

## Author

**Bandla Naga Hyndavi**  
AI Engineer Foundation Program – Week 1 Submission
