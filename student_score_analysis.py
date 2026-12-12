import pandas as pd

data = {
    "student": ["Alice", "Bob", "Charlie", "Diana", "Eve",
                "Frank", "Grace", "Henry", "Iris", "Jack"],
    "course": ["Python", "Python", "SQL", "SQL", "Python",
               "SQL", "Python", "SQL", "Python", "SQL"],
    "score": [92, 78, 85, 91, 88, 72, 95, 68, 84, 90],
    "hours_studied": [20, 12, 18, 22, 15, 8, 25, 10, 16, 19],
    "passed": [True, True, True, True, True, False, True, False, True, True],
}

df = pd.DataFrame(data)

print("=== Data ===")
print(df)
print(f"\nShape: {df.shape}")


# 1. How many students are in each course?
print("\n1. Students per course:")
print(df["course"].value_counts())


# 2. Average score per course
print("\n2. Average score per course:")
print(df.groupby("course")["score"].mean().round(1))


# 3. Top 3 students by score
print("\n3. Top 3 students:")
print(df.sort_values("score", ascending=False).head(3)[["student", "course", "score"]])


# 4. Average hours studied, passed vs didn't pass
print("\n4. Average hours studied (passed vs not passed):")
print(df.groupby("passed")["hours_studied"].mean().round(1))


# 5. Grade column: 90+ = A, 80-89 = B, 70-79 = C, below 70 = F
df["grade"] = pd.cut(df["score"], bins=[0, 70, 80, 90, 101], labels=["F", "C", "B", "A"], right=False)
print("\n5. With grade column:")
print(df[["student", "score", "grade"]])


# 6. Distribution of grades per course
print("\n6. Grades per course:")
print(pd.crosstab(df["course"], df["grade"]))
