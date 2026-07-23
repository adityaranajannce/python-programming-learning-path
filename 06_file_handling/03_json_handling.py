# Program to write and read data from a json file
import json

student = {"name": "Rahul", "age": 19, "branch": "CSE"}

with open("student.json", "w") as f:
    json.dump(student, f)

with open("student.json", "r") as f:
    data = json.load(f)
    print(data)
