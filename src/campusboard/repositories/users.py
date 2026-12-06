# Description: Find and save users, handling unique-email conflicts.
# Author: Soul Martin

from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from ..extensions import db
from ..models import User


class DuplicateEmailError(Exception):
    """The email is already associated with another account."""


def add_user(user):
    """Save a user, allowing the database to enforce email uniqueness."""
    try:
        db.session.add(user)
        db.session.commit()
    except IntegrityError as error:
        db.session.rollback()
        diagnostic = getattr(error.orig, "diag", None)
        if getattr(diagnostic, "constraint_name", None) == "uq_users_email":
            raise DuplicateEmailError from error
        raise
    except SQLAlchemyError:
        db.session.rollback()
        raise


def find_user_by_email(email):
    """Return the account with the normalized email, if it exists."""
    return db.session.scalar(db.select(User).where(User.email == email))
