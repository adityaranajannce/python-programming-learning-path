# AIML Mini Project 1: Student Performance Predictor using Linear Regression
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

data = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Marks_Obtained": [35, 40, 50, 55, 60, 68, 74, 80, 88, 95]
}
df = pd.DataFrame(data)

x = df[["Hours_Studied"]]
y = df["Marks_Obtained"]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(x_train, y_train)

print("Model R2 score:", round(model.score(x_test, y_test), 2))

hours = float(input("Enter hours studied to predict marks: "))
predicted_marks = model.predict([[hours]])
print("Predicted marks:", round(predicted_marks[0], 2))
