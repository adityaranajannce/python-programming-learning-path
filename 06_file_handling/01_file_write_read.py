# Program to write and read data from a file
with open("data.txt", "w") as f:
    f.write("Hello, this is my first file program.\n")

with open("data.txt", "r") as f:
    content = f.read()
    print(content)
