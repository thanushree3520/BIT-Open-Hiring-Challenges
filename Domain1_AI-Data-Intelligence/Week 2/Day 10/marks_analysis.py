import csv

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    students = list(reader)

marks = []

for student in students:
    marks.append(int(student["Marks"]))

print("STUDENT MARKS ANALYSIS")
print("Total Students:", len(students))
print("Total Marks:", sum(marks))
print("Average Marks:", sum(marks) / len(marks))
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))

print("\nStudents scoring above 75:")

for student in students:
    if int(student["Marks"]) > 75:
        print(student["Name"])
