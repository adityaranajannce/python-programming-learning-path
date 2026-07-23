# Mini Project: Number Guessing Game
import random

secret = random.randint(1, 100)
attempts = 0

print("I have picked a number between 1 and 100. Try to guess it.")

while True:
    guess = int(input("Enter your guess: "))
    attempts = attempts + 1

    if guess < secret:
        print("Too low, try again")
    elif guess > secret:
        print("Too high, try again")
    else:
        print("Correct! You guessed it in", attempts, "attempts")
        break
