# Program to write and read data from a csv file
import csv

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Marks"])
    writer.writerow(["Rahul", 85])
    writer.writerow(["Priya", 90])

with open("students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
