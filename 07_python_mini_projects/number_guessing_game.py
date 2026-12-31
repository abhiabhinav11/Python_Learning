
# Project 2: Number Guessing Game

import random

# Computer selects a random number between 1 and 100
secret_number = random.randint(1, 100)

# Count the number of attempts
attempts = 0

print("Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100.")

# Continue the game until the user guesses correctly
while True:

    # Take input from the user
    guess = int(input("\nEnter your guess: "))

    # Increase the attempt counter
    attempts += 1

    # Check the user's guess
    if guess < secret_number:
        print("Too Low! Try a higher number.")

    elif guess > secret_number:
        print("Too High! Try a lower number.")

    else:
        print("\nCongratulations! You guessed the correct number.")
        print("The secret number was:", secret_number)
        print("Total attempts:", attempts)
        break

print("Thank you for playing!")
