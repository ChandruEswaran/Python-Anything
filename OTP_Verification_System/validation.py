import re

def validate_email(email):

    # Remove unwanted spaces
    email = email.strip()

    # Email validation pattern
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if re.fullmatch(pattern, email):

        return True

    return False
