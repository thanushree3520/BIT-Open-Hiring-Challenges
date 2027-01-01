import csv

with open("students_dirty.csv", "r") as file:
    reader = csv.DictReader(file)

    print("MISSING VALUES")

    for row in reader:
        for column, value in row.items():
            if value == "":
                print(row["Name"], "has missing", column)
