# Program to show use of os module
import os

print("Current working directory:", os.getcwd())

os.makedirs("sample_folder", exist_ok=True)
print("Folder created: sample_folder")

print("Files in current directory:", os.listdir("."))
