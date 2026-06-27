# Project Report – Week 1 AI Foundations Assignment

**Program:** AI Engineer Foundation Program  
**Assignment:** Week 1 – Python, Data Engineering & AI Foundations  
**Date:** June 2026

---

## 1. Overview

This report summarizes the work completed for the Week 1 assignment. The assignment covered six core topics — Python & OOP, NumPy, Pandas, APIs, SQL, and Git — culminating in a mini project that integrates all of them.

---

## 2. Assignment Summary

### 2.1 Python Programming & OOP (`01_python_oop/`)

**What was done:**
- Demonstrated Python basics: variables, lists, loops, conditionals, and functions
- Built a `Person` base class and a `Student` subclass using inheritance
- Used properties (`@property`), class variables, `@classmethod`, and `__str__`
- Created a `Teacher` class also inheriting from `Person`

**Key concepts used:** Inheritance, Encapsulation, Polymorphism, Constructors

**Output:**
```
[S004] Sneha | Age: 22 | Avg: 94.8 | Grade: A | Status: Pass
Total students created: 5
```

---

### 2.2 NumPy for Scientific Computing (`02_numpy/`)

**What was done:**
- Created 1D and 2D arrays, zeros, ones, arange, and linspace arrays
- Performed arithmetic operations between arrays
- Calculated statistics: mean, median, std deviation, variance, percentiles
- Used boolean indexing and slicing
- Performed matrix operations: addition, dot product, transpose, determinant
- Reshaped arrays from 1D to 2D

**Key statistics on student marks (10 students):**

| Stat | Value |
|------|-------|
| Mean | 84.5 |
| Median | 86.0 |
| Std Dev | 7.37 |
| Max | 94 |
| Min | 70 |

---

### 2.3 Pandas for Data Analysis (`03_pandas/`)

**What was done:**
- Loaded `students.csv` into a DataFrame
- Explored shape, column types, and missing values
- Computed descriptive statistics using `.describe()`
- Filtered data (marks ≥ 90, attendance < 75)
- Added computed columns: Grade, Status, Marks_Normalized
- Sorted and ranked students
- Used `groupby()` for grade distribution
- Exported results to `outputs/students_analyzed.csv`

**Grade Distribution:**

| Grade | Count | Mean Marks |
|-------|-------|-----------|
| A | 3 | 93.67 |
| B | 3 | 86.67 |
| C | 2 | 75.00 |
| D | 1 | 65.00 |
| F | 1 | 55.00 |

---

### 2.4 APIs & Data Collection (`04_api_data_collection/`)

**What was done:**
- Used the `requests` library to call a public REST API (JSONPlaceholder)
- Fetched Users, Posts, and Comments from different endpoints
- Parsed JSON responses and displayed structured data
- Saved users to `api_users.json` and posts to `api_posts.csv`

**API Used:** `https://jsonplaceholder.typicode.com`  
**Endpoints:** `/users`, `/posts`, `/posts/1/comments`

**Outputs:** `api_users.json`, `api_posts.csv`

---

### 2.5 SQL for AI Engineers (`05_sql/`)

**What was done:**
- Created three tables: `students`, `courses`, `enrollments`
- Inserted 10 students, 4 courses, and 14 enrollments
- Ran SELECT, WHERE, ORDER BY queries
- Used aggregate functions: COUNT, MAX, MIN, AVG
- Computed grades and pass/fail using CASE WHEN
- Performed INNER JOIN across three tables
- Used a subquery to find students above average
- Executed everything in Python using SQLite3
- Exported SQL results to `outputs/sql_student_report.csv`

**SQL Aggregates:**

| Total | Highest | Lowest | Average |
|-------|---------|--------|---------|
| 10 | 96 | 55 | 81.1 |

---

### 2.6 Git & Open Source Development (`06_git_basics/`)

**What was done:**
- Documented all Git commands used in the project
- Applied `.gitignore` to exclude cache files and large outputs
- Maintained a structured commit history throughout development

**Commit History:**
1. `Initial project structure and README`
2. `Add Python OOP assignment`
3. `Add NumPy scientific computing assignment`
4. `Add Pandas data analysis assignment`
5. `Add API data collection assignment`
6. `Add SQL assignment and queries`
7. `Add mini project - Student Performance Analyzer`
8. `Add project report and final outputs`

---

## 3. Mini Project – Student Performance Analyzer (`07_mini_project/`)

### Objective
Build a complete student performance analyzer by integrating all six topics.

### Input Dataset
10 students with 5 subject marks each.

### Features Implemented
- OOP: `Student` class with computed `average`, `grade`, `status` properties
- NumPy: Statistical summary (mean, median, std, percentiles)
- Pandas: DataFrame with ranking and export
- API: Fetch external data (JSONPlaceholder users as mentors)
- SQL: Store data in SQLite and query with aggregates
- Output: `final_output.csv` with full ranked report

### Final Output (Top 5)

| Rank | Name | Average | Grade | Status |
|------|------|---------|-------|--------|
| 1 | Divya | 96.8 | A | Pass |
| 2 | Sneha | 94.8 | A | Pass |
| 3 | Akash | 88.6 | B | Pass |
| 4 | Meena | 88.4 | B | Pass |
| 5 | Priya | 86.2 | B | Pass |

---

## 4. Output Files Generated

| File | Description |
|------|-------------|
| `outputs/students_analyzed.csv` | Pandas-analyzed student data with Grade & Status |
| `outputs/sql_student_report.csv` | SQL query results exported to CSV |
| `outputs/final_output.csv` | Mini project final ranked output |
| `outputs/api_users.json` | Users fetched from API |
| `outputs/api_posts.csv` | Posts fetched from API |

---

## 5. Technologies Used

| Technology | Purpose |
|-----------|---------|
| Python 3 | Core programming language |
| NumPy | Scientific computing and statistics |
| Pandas | Data loading, analysis, and export |
| Requests | HTTP API calls |
| SQLite3 | In-memory SQL database |
| Git & GitHub | Version control and collaboration |

---

## 6. Learning Outcomes

Through this assignment, the following skills were developed and demonstrated:

- Writing clean, reusable Python code with OOP principles
- Performing fast numerical computations using NumPy arrays
- Loading, cleaning, and analyzing tabular data with Pandas
- Integrating REST APIs and handling JSON data
- Designing relational database schemas and writing SQL queries
- Using Git for version control with a meaningful commit history

---

## 7. How to Run

```bash
# Install dependencies
pip install numpy pandas requests

# Run each assignment separately
python 01_python_oop/python_oop.py
python 02_numpy/numpy_computing.py
python 03_pandas/pandas_analysis.py      # needs data/students.csv
python 04_api_data_collection/api_collection.py
python 05_sql/run_sql.py
python 06_git_basics/git_commands.py

# Run mini project
python 07_mini_project/mini_project.py
```

---

*AI Engineer Foundation Program | Week 1 Assignment*
