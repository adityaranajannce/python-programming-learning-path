# Program to show basic set operations
setA = {1, 2, 3, 4}
setB = {3, 4, 5, 6}

print("Union:", setA | setB)
print("Intersection:", setA & setB)
print("Difference:", setA - setB)

setA.add(10)
print("After adding 10:", setA)
