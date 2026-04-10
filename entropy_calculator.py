import math

def calculate_entropy(password):

    charset = 0

    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(c in "!@#$%^&*()" for c in password):
        charset += 10

    entropy = len(password) * math.log2(charset) if charset else 0

    return round(entropy, 2)