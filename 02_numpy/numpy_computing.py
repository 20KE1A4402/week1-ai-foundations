# ============================================================
# Assignment 2: NumPy for Scientific Computing
# AI Engineer Foundation Program - Week 1
# ============================================================

import numpy as np

print("=" * 50)
print("   NumPy for Scientific Computing")
print("=" * 50)

# ── 1. Array Creation ────────────────────────────────────────
print("\n[1] Array Creation")

arr1d = np.array([10, 20, 30, 40, 50])
arr2d = np.array([[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]])

zeros  = np.zeros((3, 3))
ones   = np.ones((2, 4))
rng    = np.arange(1, 11)         # 1 to 10
linsp  = np.linspace(0, 1, 5)     # 5 evenly spaced values

print("1D array    :", arr1d)
print("2D array:\n", arr2d)
print("Zeros (3x3):\n", zeros)
print("Arange 1-10 :", rng)
print("Linspace    :", linsp)


# ── 2. Array Operations ──────────────────────────────────────
print("\n[2] Array Operations")

a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])

print("a + b  :", a + b)
print("a * b  :", a * b)
print("a ** 2 :", a ** 2)
print("b / a  :", b / a)


# ── 3. Statistical Functions ─────────────────────────────────
print("\n[3] Statistical Calculations on Student Marks")

marks = np.array([91, 87, 78, 94, 85, 76, 89, 92, 83, 70])
print("Marks     :", marks)
print("Mean      :", np.mean(marks))
print("Median    :", np.median(marks))
print("Std Dev   :", np.std(marks).round(2))
print("Variance  :", np.var(marks).round(2))
print("Max       :", np.max(marks))
print("Min       :", np.min(marks))
print("Sum       :", np.sum(marks))
print("25th pct  :", np.percentile(marks, 25))
print("75th pct  :", np.percentile(marks, 75))


# ── 4. Indexing and Slicing ──────────────────────────────────
print("\n[4] Indexing and Slicing")

print("First element :", marks[0])
print("Last element  :", marks[-1])
print("First 3       :", marks[:3])
print("Marks > 85    :", marks[marks > 85])
print("Marks 60-80   :", marks[(marks >= 60) & (marks <= 80)])


# ── 5. Matrix Operations ─────────────────────────────────────
print("\n[5] Matrix Operations")

mat_a = np.array([[1, 2], [3, 4]])
mat_b = np.array([[5, 6], [7, 8]])

print("Matrix A:\n", mat_a)
print("Matrix B:\n", mat_b)
print("A + B:\n", mat_a + mat_b)
print("A @ B (dot product):\n", mat_a @ mat_b)
print("Transpose of A:\n", mat_a.T)
print("Determinant of A:", np.linalg.det(mat_a).round(2))


# ── 6. Reshaping ─────────────────────────────────────────────
print("\n[6] Reshaping Arrays")

flat = np.arange(1, 13)
matrix_3x4 = flat.reshape(3, 4)
matrix_4x3 = flat.reshape(4, 3)
print("Original     :", flat)
print("Reshaped 3x4:\n", matrix_3x4)
print("Reshaped 4x3:\n", matrix_4x3)

print("\n✅ NumPy assignment completed!")
