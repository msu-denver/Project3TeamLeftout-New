# Description: Validate registration and create student/teacher accounts.
# Author: Soul Martin

from hmac import compare_digest

from email_validator import EmailNotValidError, validate_email

from ..models import User
from ..repositories.users import DuplicateEmailError, add_user


class RegistrationError(ValueError):
    """Registration could not be completed with the supplied information."""


def register_user(name, email, password, role, teacher_code, expected_code):
    """Validate input before saving a new account."""
    name = name.strip()
    email = email.strip()
    if not name or not email or not password or not role:
        raise RegistrationError("Please fill in all required fields.")
    if len(name) > 100:
        raise RegistrationError("Your name must be 100 characters or fewer.")
    try:
        # No network/DNS lookup: validate format and normalize the address.
        email = validate_email(email, check_deliverability=False).normalized
        email = email.casefold()
    except EmailNotValidError as error:
        raise RegistrationError(
            "Please enter a valid email address."
        ) from error
    if len(email) > 254:
        raise RegistrationError("Please enter a valid email address.")
    if not 8 <= len(password) <= 128:
        raise RegistrationError("Use a password between 8 and 128 characters.")
    if role not in ("student", "teacher"):
        raise RegistrationError("Please select Student or Teacher.")
    if role == "teacher":
        # Fail closed when no access code is configured. Never save the code.
        if not expected_code or not compare_digest(
            teacher_code.encode("utf-8"), expected_code.encode("utf-8")
        ):
            raise RegistrationError(
                "Please enter a valid teacher access code."
            )

    user = User(name=name, email=email, role=role)
    user.set_password(password)
    try:
        add_user(user)
    except DuplicateEmailError as error:
        raise RegistrationError("That email is already registered.") from error
    return user
