# Description: Validate credentials using the registered user's password hash.
# Author: Soul Martin

from email_validator import EmailNotValidError, validate_email
from werkzeug.security import check_password_hash, generate_password_hash

from ..repositories.users import find_user_by_email


# Do comparable password-hash work for an unknown email to reduce timing leaks.
_DUMMY_HASH = generate_password_hash("unused-account-password")


def authenticate_user(email, password):
    """Return a verified User, or None for invalid credentials."""
    if not 1 <= len(password) <= 128 or len(email) > 254:
        return None
    try:
        email = validate_email(
            email.strip(), check_deliverability=False
        ).normalized.casefold()
    except EmailNotValidError:
        return None
    if len(email) > 254:
        return None
    user = find_user_by_email(email)
    if user is None:
        check_password_hash(_DUMMY_HASH, password)
        return None
    return user if user.check_password(password) else None
