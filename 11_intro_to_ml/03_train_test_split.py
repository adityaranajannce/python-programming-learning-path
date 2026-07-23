# Program to show train test split
from sklearn.model_selection import train_test_split
import numpy as np

x = np.array(range(1, 21)).reshape(-1, 1)
y = np.array(range(1, 21)) * 2

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

print("Training data size:", len(x_train))
print("Testing data size:", len(x_test))
print("Test inputs:", x_test.flatten())
print("Test outputs:", y_test)
