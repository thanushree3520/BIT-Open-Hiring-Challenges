import csv

with open("students_dirty.csv", "r") as file:
    reader = csv.DictReader(file)
    students = list(reader)

cleaned_students = []
seen = set()

for student in students:

    student["Name"] = student["Name"].strip().title()
    student["Department"] = student["Department"].strip().upper()

    if student["Age"] == "":
        student["Age"] = "18"

    if student["Marks"] == "":
        student["Marks"] = "0"

    key = (
        student["Name"],
        student["Age"],
        student["Department"],
        student["Marks"]
    )

    if key not in seen:
        seen.add(key)
        cleaned_students.append(student)

with open("cleaned_students.csv", "w", newline="") as file:
    fields = ["Name", "Age", "Department", "Marks"]
    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(cleaned_students)

print("DATA CLEANED SUCCESSFULLY")
print("Original Records:", len(students))
print("Cleaned Records:", len(cleaned_students))
