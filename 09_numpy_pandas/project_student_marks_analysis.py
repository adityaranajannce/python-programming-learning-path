# Mini Project: Student Marks Analysis using Pandas
import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Aman", "Sneha", "Vikas"],
    "Math": [85, 92, 60, 74, 55],
    "Science": [78, 88, 65, 80, 60],
    "English": [90, 85, 70, 72, 65]
}

df = pd.DataFrame(data)
df["Total"] = df["Math"] + df["Science"] + df["English"]
df["Percentage"] = (df["Total"] / 300) * 100

print(df)
print("\nTopper:")
print(df.loc[df["Percentage"].idxmax()])

print("\nClass average percentage:", round(df["Percentage"].mean(), 2))
