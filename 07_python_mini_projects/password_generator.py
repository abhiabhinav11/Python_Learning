
# Project 6: Password Generator

import random
import string

# Function to generate a password
def generate_password(length):

    # Available characters for the password
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    # Combine all character types
    all_characters = letters + numbers + symbols

    # Empty password
    password = ""

    # Generate password using a loop
    for i in range(length):

        # Select a random character
        character = random.choice(all_characters)

        # Add character to password
        password += character

    return password


# Main program
print("================================")
print("       PASSWORD GENERATOR")
print("================================")

# Take password length from user
try:
    length = int(input("Enter password length: "))

    # Check whether length is valid
    if length < 4:

        print("Password length must be at least 4.")

    else:

        # Generate password
        password = generate_password(length)

        # Display generated password
        print("\nYour Generated Password:", password)

except ValueError:

    print("Invalid input! Please enter a number.")

print("\nThank you for using Password Generator!")
