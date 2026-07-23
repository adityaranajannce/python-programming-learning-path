# Program to implement simple linear regression from scratch
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

n = len(x)
mean_x = sum(x) / n
mean_y = sum(y) / n

numerator = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
denominator = sum((x[i] - mean_x) ** 2 for i in range(n))

slope = numerator / denominator
intercept = mean_y - slope * mean_x

print("Slope (m) =", slope)
print("Intercept (c) =", intercept)

test_x = 6
predicted_y = slope * test_x + intercept
print("Predicted value for x =", test_x, "is", predicted_y)
