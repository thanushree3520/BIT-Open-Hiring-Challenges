import csv

with open("cleaned_students.csv", "r") as file:
    reader = csv.DictReader(file)

    print("CLEANED STUDENT DATASET")

    for row in reader:
        print(row)
