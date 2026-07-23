# Program to show variable length arguments
def total_sum(*numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total

print("Sum =", total_sum(1, 2, 3))
print("Sum =", total_sum(5, 10, 15, 20))
