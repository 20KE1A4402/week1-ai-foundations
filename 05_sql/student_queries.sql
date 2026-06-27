-- ============================================================
-- Assignment 5: SQL for AI Engineers
-- AI Engineer Foundation Program - Week 1
-- ============================================================

-- ── TABLE CREATION ──────────────────────────────────────────

CREATE TABLE IF NOT EXISTS students (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    name       TEXT    NOT NULL,
    age        INTEGER NOT NULL,
    subject    TEXT    NOT NULL,
    marks      INTEGER NOT NULL,
    attendance INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS courses (
    course_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT    NOT NULL,
    instructor  TEXT    NOT NULL,
    credits     INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id    INTEGER REFERENCES students(id),
    course_id     INTEGER REFERENCES courses(course_id),
    enrolled_date TEXT
);


-- ── DATA INSERTION ───────────────────────────────────────────

INSERT INTO students (name, age, subject, marks, attendance) VALUES
    ('Akash',  20, 'Data Science',    91, 92),
    ('Priya',  21, 'Data Science',    87, 88),
    ('Rahul',  20, 'Data Science',    78, 75),
    ('Sneha',  22, 'Data Science',    94, 98),
    ('Vikram', 21, 'Data Science',    85, 80),
    ('Anjali', 20, 'Data Science',    72, 70),
    ('Kiran',  22, 'Data Science',    65, 68),
    ('Meena',  21, 'Data Science',    88, 90),
    ('Arjun',  20, 'Data Science',    55, 60),
    ('Divya',  21, 'Data Science',    96, 95);

INSERT INTO courses (course_name, instructor, credits) VALUES
    ('Python Programming',  'Dr. Sharma',  4),
    ('Data Engineering',    'Prof. Reddy', 3),
    ('Machine Learning',    'Dr. Gupta',   4),
    ('SQL & Databases',     'Prof. Mehta', 3);

INSERT INTO enrollments (student_id, course_id, enrolled_date) VALUES
    (1, 1, '2024-01-10'), (1, 2, '2024-01-10'),
    (2, 1, '2024-01-10'), (2, 3, '2024-01-10'),
    (3, 2, '2024-01-11'), (3, 4, '2024-01-11'),
    (4, 1, '2024-01-11'), (4, 3, '2024-01-11'),
    (5, 4, '2024-01-12'), (6, 1, '2024-01-12'),
    (7, 2, '2024-01-12'), (8, 3, '2024-01-12'),
    (9, 4, '2024-01-13'), (10,1, '2024-01-13');


-- ── BASIC QUERIES ────────────────────────────────────────────

-- 1. Select all students
SELECT * FROM students;

-- 2. Select specific columns
SELECT name, marks, attendance FROM students;

-- 3. Filter: students with marks >= 90
SELECT name, marks
FROM students
WHERE marks >= 90
ORDER BY marks DESC;

-- 4. Filter: students with low attendance
SELECT name, attendance
FROM students
WHERE attendance < 75
ORDER BY attendance;


-- ── AGGREGATE QUERIES ────────────────────────────────────────

-- 5. Overall statistics
SELECT
    COUNT(*)        AS total_students,
    MAX(marks)      AS highest_marks,
    MIN(marks)      AS lowest_marks,
    AVG(marks)      AS average_marks,
    AVG(attendance) AS avg_attendance
FROM students;

-- 6. Count students per grade band
SELECT
    CASE
        WHEN marks >= 90 THEN 'A'
        WHEN marks >= 80 THEN 'B'
        WHEN marks >= 70 THEN 'C'
        WHEN marks >= 60 THEN 'D'
        ELSE 'F'
    END AS grade,
    COUNT(*) AS student_count
FROM students
GROUP BY grade
ORDER BY grade;


-- ── COMPUTED COLUMNS ─────────────────────────────────────────

-- 7. Pass/Fail status and grade in one query
SELECT
    name,
    marks,
    attendance,
    CASE
        WHEN marks >= 90 THEN 'A'
        WHEN marks >= 80 THEN 'B'
        WHEN marks >= 70 THEN 'C'
        WHEN marks >= 60 THEN 'D'
        ELSE 'F'
    END AS grade,
    CASE WHEN marks >= 50 THEN 'Pass' ELSE 'Fail' END AS status
FROM students
ORDER BY marks DESC;


-- ── JOINS ────────────────────────────────────────────────────

-- 8. Students with their enrolled courses
SELECT
    s.name        AS student_name,
    c.course_name,
    c.instructor,
    e.enrolled_date
FROM enrollments e
JOIN students s ON e.student_id = s.id
JOIN courses  c ON e.course_id  = c.course_id
ORDER BY s.name;

-- 9. Number of enrollments per course
SELECT
    c.course_name,
    COUNT(e.enrollment_id) AS enrolled_students
FROM courses c
LEFT JOIN enrollments e ON c.course_id = e.course_id
GROUP BY c.course_name
ORDER BY enrolled_students DESC;


-- ── SUBQUERIES ───────────────────────────────────────────────

-- 10. Students above average marks
SELECT name, marks
FROM students
WHERE marks > (SELECT AVG(marks) FROM students)
ORDER BY marks DESC;
