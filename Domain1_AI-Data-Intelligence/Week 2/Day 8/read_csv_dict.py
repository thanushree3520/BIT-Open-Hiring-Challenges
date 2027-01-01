import csv

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print("Name:", row["Name"])sese
        print("Department:", row["Department"])
        print("Marks:", row["Marks"])
        print("----------------")
