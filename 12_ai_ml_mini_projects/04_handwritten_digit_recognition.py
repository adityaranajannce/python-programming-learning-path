# AIML Mini Project 4: Handwritten Digit Recognition using KNN
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import matplotlib.pyplot as plt

digits = load_digits()
x = digits.data
y = digits.target

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

model = KNeighborsClassifier(n_neighbors=5)
model.fit(x_train, y_train)

accuracy = model.score(x_test, y_test)
print("Model accuracy:", round(accuracy * 100, 2), "%")

sample_index = 0
prediction = model.predict([x_test[sample_index]])
print("Predicted digit:", prediction[0])

plt.imshow(x_test[sample_index].reshape(8, 8), cmap="gray")
plt.title("Predicted: " + str(prediction[0]))
plt.savefig("digit_prediction.png")
plt.show()
