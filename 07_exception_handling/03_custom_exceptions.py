# Program to show custom exceptions
class NegativeNumberError(Exception):
    pass

def check_positive(num):
    if num < 0:
        raise NegativeNumberError("Number cannot be negative")
    return num

try:
    n = int(input("Enter a number: "))
    check_positive(n)
    print("Number is valid:", n)
except NegativeNumberError as e:
    print("Custom Error:", e)
