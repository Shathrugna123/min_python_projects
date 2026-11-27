
print("===== PASSWORD GENERATOR =====")

import string
import secrets

def generate_password(length, use_digits, use_special):
    if length < 8:
        print("Password length should be at least 8 characters.")
        return None

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_characters = string.punctuation

    # Character sets selected by the user
    character_sets = [lowercase, uppercase]

    if use_digits:
        character_sets.append(digits)

    if use_special:
        character_sets.append(special_characters)

    # Ensure at least one character from each selected set
    password = [
        secrets.choice(char_set)
        for char_set in character_sets
    ]

    # Combine all selected character sets
    all_characters = ''.join(character_sets)

    # Fill remaining password length
    for i in range(length - len(password)):
        password.append(secrets.choice(all_characters))

    # Securely shuffle password
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)


# Get user input
password_length = int(input("Enter password length (minimum 8): "))

use_digits = input("Include numbers? (yes/no): ").lower() == "yes"

use_special = input("Include special characters? (yes/no): ").lower() == "yes"

# Generate password
result = generate_password(password_length, use_digits, use_special)

if result:
    print("\nGenerated Password:", result)
