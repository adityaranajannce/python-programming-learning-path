# Mini Project: Student Management System
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print(self.roll_no, "-", self.name, "-", self.marks, "marks")

students = []

while True:
    print("\n1. Add Student  2. Show All  3. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        roll_no = input("Enter roll number: ")
        marks = float(input("Enter marks: "))
        students.append(Student(name, roll_no, marks))

    elif choice == 2:
        for s in students:
            s.display()

    elif choice == 3:
        break

    else:
        print("Invalid choice")
