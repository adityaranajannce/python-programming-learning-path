# Program to show use of break, continue and pass
print("Using break:")
for i in range(1, 11):
    if i == 6:
        break
    print(i, end=" ")
print()

print("Using continue:")
for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print()

print("Using pass:")
for i in range(1, 5):
    if i == 3:
        pass
    print(i, end=" ")
print()
