# Mini Project: Contact Book using JSON file
import json
import os

FILE_NAME = "contacts.json"

def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return {}

def save_contacts(contacts):
    with open(FILE_NAME, "w") as f:
        json.dump(contacts, f)

contacts = load_contacts()

while True:
    print("\n1. Add Contact  2. Show Contacts  3. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        number = input("Enter number: ")
        contacts[name] = number
        save_contacts(contacts)

    elif choice == 2:
        for name, number in contacts.items():
            print(name, ":", number)

    elif choice == 3:
        break

    else:
        print("Invalid choice")
