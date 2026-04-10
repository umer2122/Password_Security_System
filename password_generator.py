import random
import string

def generate_password(length=12, upper=True, numbers=True, symbols=True):

    characters = string.ascii_lowercase

    if upper:
        characters += string.ascii_uppercase
    if numbers:
        characters += string.digits
    if symbols:
        characters += "!@#$%^&*()"

    password = ''.join(random.choice(characters) for _ in range(length))

    return password