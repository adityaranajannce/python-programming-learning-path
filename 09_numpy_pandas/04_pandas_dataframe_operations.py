# Program to show basic pandas dataframe operations
import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Aman", "Sneha"],
    "Marks": [85, 90, 78, 60]
}
df = pd.DataFrame(data)

print("First 2 rows:\n", df.head(2))
print("\nMarks column:\n", df["Marks"])
print("\nAverage marks:", df["Marks"].mean())

passed = df[df["Marks"] >= 70]
print("\nStudents who passed:\n", passed)
