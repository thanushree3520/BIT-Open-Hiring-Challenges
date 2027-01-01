def clean_name(name):
    return name.strip().title()


def clean_department(department):
    return department.strip().upper()


def clean_marks(marks):
    return int(marks)


student = {
    "name": "  arun kumar  ",
    "department": "  ai & ds ",
    "marks": "85"
}

student["name"] = clean_name(student["name"])
student["department"] = clean_department(student["department"])
student["marks"] = clean_marks(student["marks"])

print("CLEANED STUDENT RECORD")
print(student)
