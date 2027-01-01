# LIST OPERATIONS
students = ["Arun", "Priya", "Kavin"]

students.append("Divya")
students.remove("Kavin")

print("Updated Student List:", students)

# TUPLE OPERATIONS
marks = (85, 90, 78, 95)

print("First Mark:", marks[0])
print("Total Marks:", sum(marks))

# DICTIONARY OPERATIONS
student = {
    "Name": "Arun",
    "Age": 19,
    "Marks": 85
}

student["Department"] = "AI & DS"
student["Marks"] = 92

print("Updated Student Details:", student)
print("Student Name:", student["Name"])
