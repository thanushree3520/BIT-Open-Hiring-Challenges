import csv

departments = {}

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for student in reader:
        department = student["Department"]
        marks = int(student["Marks"])

        if department not in departments:
            departments[department] = []

        departments[department].append(marks)

print("DEPARTMENT-WISE ANALYSIS")

for department, marks in departments.items():
    average = sum(marks) / len(marks)

    print(department)
    print("Students:", len(marks))
    print("Average Marks:", average)
    print("----------------")
