# Program to show basic pandas series and dataframe
import pandas as pd

marks = pd.Series([85, 90, 78, 92], name="Marks")
print("Series:\n", marks)

data = {
    "Name": ["Rahul", "Priya", "Aman"],
    "Marks": [85, 90, 78]
}
df = pd.DataFrame(data)
print("\nDataFrame:\n", df)
