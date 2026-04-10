COMMON_PASSWORDS = [
    "123456",
    "password",
    "qwerty",
    "admin",
    "abc123",
    "letmein"
]

def detect_pattern(password):

    warnings = []

    if password.lower() in COMMON_PASSWORDS:
        warnings.append("Common password detected")

    if "123" in password:
        warnings.append("Sequential numbers detected")

    if "abc" in password.lower():
        warnings.append("Alphabet sequence detected")

    if password == password[::-1]:
        warnings.append("Palindrome pattern detected")

    return warnings