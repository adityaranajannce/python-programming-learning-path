# Program to find sum of digits of a number using while loop
num = int(input("Enter a number: "))
total = 0

while num != 0:
    digit = num % 10
    total = total + digit
    num = num // 10

print("Sum of digits =", total)
