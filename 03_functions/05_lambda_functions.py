# Program to show use of lambda functions
square = lambda x: x * x
add = lambda a, b: a + b

print("Square of 5 =", square(5))
print("Sum =", add(10, 20))

numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x * x, numbers))
print("Squares:", squares)
