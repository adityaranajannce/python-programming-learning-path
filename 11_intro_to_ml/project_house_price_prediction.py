# Mini Project: House Price Prediction using Linear Regression
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

data = {
    "Area_sqft": [800, 1000, 1200, 1500, 1800, 2000, 2200, 2500],
    "Price_lakhs": [40, 50, 58, 70, 85, 95, 105, 120]
}
df = pd.DataFrame(data)

x = df[["Area_sqft"]]
y = df["Price_lakhs"]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=42)

model = LinearRegression()
model.fit(x_train, y_train)

accuracy = model.score(x_test, y_test)
print("Model R2 score:", round(accuracy, 2))

new_area = [[1700]]
predicted_price = model.predict(new_area)
print("Predicted price for 1700 sqft house:", round(predicted_price[0], 2), "lakhs")
