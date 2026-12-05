# Description: Save registered users and handle unique-email conflicts.
# Author: Soul Martin

from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from ..extensions import db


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
