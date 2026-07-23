# Program to show basic dictionary operations
student = {"name": "Rahul", "age": 19, "branch": "CSE"}

print("Name:", student["name"])

student["marks"] = 85
print("After adding marks:", student)

for key, value in student.items():
    print(key, ":", value)
