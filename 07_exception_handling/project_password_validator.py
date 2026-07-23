# Mini Project: Password Validator using exceptions
class WeakPasswordError(Exception):
    pass

def validate_password(password):
    if len(password) < 8:
        raise WeakPasswordError("Password must be at least 8 characters")
    if not any(ch.isdigit() for ch in password):
        raise WeakPasswordError("Password must contain at least one digit")
    if not any(ch.isupper() for ch in password):
        raise WeakPasswordError("Password must contain at least one uppercase letter")
    return True

password = input("Enter a password: ")

try:
    validate_password(password)
    print("Password is strong")
except WeakPasswordError as e:
    print("Weak Password:", e)
