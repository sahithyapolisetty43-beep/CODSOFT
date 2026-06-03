# Password Generator using Python

import random
import string

def generate_password(length):
    # Combine uppercase, lowercase, digits, and special characters
    characters = string.ascii_letters + string.digits + string.punctuation

    # Generate password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# User Input
length = int(input("Enter the desired password length: "))

# Generate and Display Password
password = generate_password(length)

print("\nGenerated Password:")
print(password)