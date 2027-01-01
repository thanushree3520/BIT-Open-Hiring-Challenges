import csv
import matplotlib.pyplot as plt

names = []
marks = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for student in reader:
        names.append(student["Name"])
        marks.append(int(student["Marks"]))

plt.bar(names, marks)

plt.title("Student Marks Analysis")
plt.xlabel("Student Names")
plt.ylabel("Marks")

plt.ylim(0, 100)
plt.show()