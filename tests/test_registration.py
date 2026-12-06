# Description: US1 validation and PostgreSQL registration tests.
# Author: Soul Martin

import os
import re
import unittest
from unittest.mock import patch
from uuid import uuid4

from sqlalchemy import delete, select, text

from src.campusboard import create_app, database_url
from src.campusboard.extensions import db
from src.campusboard.models import User
from src.campusboard.services.registration import (
    RegistrationError,
    register_user,
)


class RegistrationValidationTests(unittest.TestCase):
    """Test business rules without opening a database connection."""

    def data(self, **changes):
        return {
            "name": "Test Student",
            "email": "Student@example.com",
            "password": "SamplePass123!",
            "role": "student",
            "teacher_code": "",
            "expected_code": "private-test-code",
            **changes,
        }

    @patch("src.campusboard.services.registration.add_user")
    def test_valid_student_is_normalized_and_hashed(self, save_user):
        user = register_user(**self.data())
        self.assertEqual(user.email, "student@example.com")
        self.assertEqual(user.role, "student")
        self.assertNotEqual(user.password_hash, "SamplePass123!")
        self.assertTrue(user.check_password("SamplePass123!"))
        self.assertFalse(user.check_password("wrong-password"))
        save_user.assert_called_once_with(user)

    @patch("src.campusboard.services.registration.add_user")
    def test_invalid_input_never_reaches_database(self, save_user):
        cases = (
            {"name": "   "}, {"email": ""}, {"email": "not-an-email"},
            {"password": ""}, {"password": "short"}, {"role": ""},
            {"role": "admin"}, {"name": "x" * 101},
            {"password": "x" * 129},
        )
        for changes in cases:
            with self.subTest(changes=changes):
                with self.assertRaises(RegistrationError):
                    register_user(**self.data(**changes))
        save_user.assert_not_called()

    @patch("src.campusboard.services.registration.add_user")
    def test_teacher_requires_configured_valid_code(self, save_user):
        for changes in (
            {"teacher_code": ""}, {"teacher_code": "wrong"},
            {"teacher_code": "", "expected_code": ""},
        ):
            with self.subTest(changes=changes):
                with self.assertRaises(RegistrationError):
                    register_user(**self.data(role="teacher", **changes))
        save_user.assert_not_called()
        user = register_user(**self.data(
            role="teacher", teacher_code="private-test-code"
        ))
        self.assertEqual(user.role, "teacher")
        save_user.assert_called_once_with(user)


@unittest.skipUnless(
    os.environ.get("RUN_REGISTRATION_DB_TESTS") == "1",
    "Set RUN_REGISTRATION_DB_TESTS=1 to run PostgreSQL integration tests.",
)
class RegistrationDatabaseTests(unittest.TestCase):
    """Exercise actual Flask routes and PostgreSQL in a private test schema."""

    @classmethod
    def setUpClass(cls):
        uri = os.environ.get("TEST_DATABASE_URL") or database_url()
        if not uri:
            raise RuntimeError("Configure the PostgreSQL test database first.")
        cls.schema = f"test_us1_{uuid4().hex}"
        cls.admin_app = create_app({
            "TESTING": True,
            "SECRET_KEY": "test-only-secret",
            "SQLALCHEMY_DATABASE_URI": uri,
        })
        with cls.admin_app.app_context():
            if db.engine.dialect.name != "postgresql":
                raise RuntimeError("US1 integration tests require PostgreSQL.")
            with db.engine.begin() as connection:
                connection.execute(text(f'CREATE SCHEMA "{cls.schema}"'))
        cls.addClassCleanup(cls.drop_test_schema)
        cls.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "test-only-secret",
            "TEACHER_ACCESS_CODE": "private-test-code",
            "SQLALCHEMY_DATABASE_URI": uri,
            "SQLALCHEMY_ENGINE_OPTIONS": {
                "connect_args": {"options": f"-csearch_path={cls.schema}"},
                "hide_parameters": True,
            },
        })
        with cls.app.app_context():
            db.create_all()

    @classmethod
    def drop_test_schema(cls):
        if hasattr(cls, "app"):
            with cls.app.app_context():
                db.engine.dispose()
        with cls.admin_app.app_context():
            with db.engine.begin() as connection:
                connection.execute(text(f'DROP SCHEMA "{cls.schema}" CASCADE'))
            db.engine.dispose()

    def setUp(self):
        with self.app.app_context():
            db.session.execute(delete(User))
            db.session.commit()
        self.client = self.app.test_client()

    def post_registration(self, **changes):
        page = self.client.get("/register")
        self.assertEqual(page.status_code, 200)
        token = re.search(
            r'name="csrf_token" value="([^"]+)"', page.get_data(as_text=True)
        )
        self.assertIsNotNone(token)
        data = {
            "name": "Test Student",
            "email": "student@example.com",
            "password": "SamplePass123!",
            "role": "student",
            "teacher_code": "",
            "csrf_token": token.group(1),
            **changes,
        }
        return self.client.post("/register", data=data, follow_redirects=True)

    def user_count(self):
        with self.app.app_context():
            return len(db.session.scalars(select(User)).all())

    def test_student_registers_and_password_is_hashed(self):
        response = self.post_registration()
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Your account was created successfully", response.data)
        with self.app.app_context():
            user = db.session.scalars(select(User)).one()
            self.assertEqual(user.email, "student@example.com")
            self.assertEqual(user.name, "Test Student")
            self.assertEqual(user.role, "student")
            self.assertIsNotNone(user.created_at)
            self.assertNotEqual(user.password_hash, "SamplePass123!")
            self.assertTrue(user.check_password("SamplePass123!"))
        with self.client.session_transaction() as session:
            self.assertNotIn("_user_id", session)  # US2 handles login.

    def test_duplicate_email_is_case_insensitive_and_rollback_works(self):
        self.post_registration()
        response = self.post_registration(email="STUDENT@EXAMPLE.COM")
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"already registered", response.data)
        self.assertEqual(self.user_count(), 1)
        response = self.post_registration(email="another@example.com")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.user_count(), 2)

    def test_missing_and_invalid_fields_are_rejected(self):
        for changes in (
            {"name": ""}, {"email": ""}, {"password": ""},
            {"email": "invalid"}, {"password": "short"}, {"role": "admin"},
            {"role": ""},
        ):
            with self.subTest(changes=changes):
                self.assertEqual(
                    self.post_registration(**changes).status_code, 400
                )
        self.assertEqual(self.user_count(), 0)

    def test_teacher_with_valid_code_registers(self):
        response = self.post_registration(
            role="teacher", teacher_code="private-test-code"
        )
        self.assertEqual(response.status_code, 200)
        with self.app.app_context():
            user = db.session.scalars(select(User)).one()
            self.assertEqual(user.role, "teacher")

    def test_teacher_with_missing_or_wrong_code_is_rejected(self):
        for code in ("", "wrong-code"):
            with self.subTest(code=code):
                response = self.post_registration(role="teacher", teacher_code=code)
                self.assertEqual(response.status_code, 400)
                self.assertIn(
                    b"valid teacher access code", response.data
                )
        self.assertEqual(self.user_count(), 0)

    def test_csrf_token_is_required(self):
        response = self.client.post("/register", data={"role": "teacher"})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.user_count(), 0)


if __name__ == "__main__":
    unittest.main()
