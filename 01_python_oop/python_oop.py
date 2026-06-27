# ============================================================
# Assignment 1: Python Programming & OOP
# AI Engineer Foundation Program - Week 1
# ============================================================

# ── PART A: Basic Python ─────────────────────────────────────

# Variables and data types
student_name = "Sneha"
student_age  = 21
student_gpa  = 9.2
is_enrolled  = True

print("=== PART A: Basic Python ===")
print(f"Name    : {student_name}")
print(f"Age     : {student_age}")
print(f"GPA     : {student_gpa}")
print(f"Enrolled: {is_enrolled}")

# Lists, loops, and conditionals
marks = [85, 92, 78, 95, 88]
print("\nSubject Marks:", marks)
print("Total        :", sum(marks))
print("Average      :", sum(marks) / len(marks))

# Loop with condition
print("\nSubject-wise result:")
subjects = ["Math", "Physics", "Chemistry", "CS", "English"]
for subject, mark in zip(subjects, marks):
    status = "Pass" if mark >= 50 else "Fail"
    print(f"  {subject:<10} : {mark}  → {status}")

# Functions
def calculate_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

print("\nGrades:")
for subject, mark in zip(subjects, marks):
    print(f"  {subject:<10} : {calculate_grade(mark)}")


# ── PART B: Object-Oriented Programming ──────────────────────

print("\n=== PART B: Object-Oriented Programming ===")

class Person:
    """Base class representing a person."""
    def __init__(self, name, age):
        self.name = name
        self.age  = age

    def introduce(self):
        return f"Hi, I am {self.name}, aged {self.age}."


class Student(Person):
    """Student class inheriting from Person."""
    student_count = 0   # class variable

    def __init__(self, name, age, student_id, marks):
        super().__init__(name, age)
        self.student_id = student_id
        self.marks      = marks          # list of marks
        Student.student_count += 1

    # Properties
    @property
    def average(self):
        return sum(self.marks) / len(self.marks)

    @property
    def grade(self):
        return calculate_grade(self.average)

    @property
    def status(self):
        return "Pass" if self.average >= 50 else "Fail"

    # Methods
    def get_report(self):
        return (f"[{self.student_id}] {self.name} | Age: {self.age} | "
                f"Avg: {self.average:.1f} | Grade: {self.grade} | Status: {self.status}")

    def __str__(self):
        return self.get_report()

    @classmethod
    def get_count(cls):
        return f"Total students created: {cls.student_count}"


class Teacher(Person):
    """Teacher class inheriting from Person."""
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        return f"I am Prof. {self.name}, I teach {self.subject}."


# Create objects
students = [
    Student("Akash",  20, "S001", [91, 85, 88, 92, 87]),
    Student("Priya",  21, "S002", [87, 90, 82, 79, 93]),
    Student("Rahul",  20, "S003", [78, 72, 80, 75, 70]),
    Student("Sneha",  22, "S004", [94, 96, 91, 98, 95]),
    Student("Vikram", 21, "S005", [85, 80, 88, 83, 79]),
]

teacher = Teacher("Ramesh", 45, "Data Science")

print(teacher.introduce())
print()

print("Student Reports:")
for s in students:
    print(" ", s)

print()
print(Student.get_count())
