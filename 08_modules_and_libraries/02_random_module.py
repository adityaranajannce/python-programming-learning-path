# Program to show use of random module
import random

print("Random number between 1 and 100:", random.randint(1, 100))

fruits = ["apple", "banana", "cherry", "mango"]
print("Random fruit:", random.choice(fruits))

random.shuffle(fruits)
print("Shuffled list:", fruits)
