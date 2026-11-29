from string import ascii_lowercase, ascii_uppercase, digits


def is_valid_password(password: str) -> bool:
    """Check the length and ASCII character rules for this exercise."""
    return (
        len(password) >= 8
        and any(character in ascii_uppercase for character in password)
        and any(character in ascii_lowercase for character in password)
        and any(character in digits for character in password)
    )
