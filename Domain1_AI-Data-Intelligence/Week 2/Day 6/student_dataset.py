students = [
    {"name": "Arun", "marks": 85},
    {"name": "Priya", "marks": 92},
    {"name": "Kavin", "marks": 65},
    {"name": "Divya", "marks": 78},
    {"name": "Rahul", "marks": 55}
]

print("STUDENT DATASET")

for student in students:
    print(student["name"], student["marks"])

total = 0

for student in students:
    total += student["marks"]

average = total / len(students)

print("Average Marks:", average)

print("Students scoring above 75:")

for student in students:
    if student["marks"] > 75:
        print(student["name"])
