import csv

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    students = list(reader)

print("DATASET ANALYSIS")

print("Total Students:", len(students))

print("Columns:", list(students[0].keys()))

marks = []

for student in students:
    marks.append(int(student["Marks"]))

print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))
print("Average Marks:", sum(marks) / len(marks))
