"""Data Science Fundamentals - Python basics, statistics and data types.
Author: Manaswi Deshmukh
"""
import statistics as st

# Python basics
marks = [72, 85, 90, 66, 85, 78, 95, 85, 60, 88]
print("Total:", sum(marks), "Average:", sum(marks) / len(marks))
passed = [m for m in marks if m >= 70]
print("Passed >=70:", passed)

def grade(m):
    return "A" if m >= 85 else "B" if m >= 70 else "C"

print([grade(m) for m in marks])
student = {"name": "Asha", "age": 21, "skills": ["Python", "SQL"]}
student["skills"].append("Statistics")
print(student)

# Statistics
print("Mean:", st.mean(marks))
print("Median:", st.median(marks))
print("Mode:", st.mode(marks))
print("Variance:", round(st.pvariance(marks), 2))
print("Std Dev:", round(st.pstdev(marks), 2))
print("Range:", max(marks) - min(marks))
print("Quartiles:", st.quantiles(marks, n=4, method="inclusive"))

# Data types
for v in [25, 3.14, "data", True, [1, 2], (1, 2), {"a": 1}, {1, 2}]:
    print(repr(v), type(v).__name__)
