# Program to show numpy array operations
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Addition:", a + b)
print("Multiplication:", a * b)
print("Mean of a:", np.mean(a))
print("Sum of a:", np.sum(a))
print("Max of b:", np.max(b))

matrix = np.array([[1, 2], [3, 4]])
print("Matrix:\n", matrix)
print("Transpose:\n", matrix.T)
