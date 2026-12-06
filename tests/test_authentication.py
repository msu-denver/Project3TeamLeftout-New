# Description: Test US2 credential checks and login/logout behavior.
# Author: Soul Martin

import os
import re
import unittest
from unittest.mock import patch
from uuid import uuid4

from sqlalchemy import text

from src.campusboard import create_app, database_url
from src.campusboard.auth import safe_next_url
from src.campusboard.extensions import db
from src.campusboard.models import User
from src.campusboard.services.authentication import authenticate_user


class AuthenticationTests(unittest.TestCase):
    """Check credential handling without connecting to a database."""

    @patch("src.campusboard.services.authentication.find_user_by_email")
    def test_password_verification_and_email_normalization(self, find_user):
        user = User(name="Student", email="student@example.com", role="student")
        user.set_password("SamplePass123!")
        find_user.return_value = user
        self.assertIs(authenticate_user(
            " STUDENT@EXAMPLE.COM ", "SamplePass123!"
        ), user)
        find_user.assert_called_once_with("student@example.com")
        self.assertIsNone(authenticate_user("student@example.com", "wrong"))

    @patch("src.campusboard.services.authentication.find_user_by_email")
    def test_missing_user_and_invalid_input(self, find_user):
        find_user.return_value = None
        self.assertIsNone(authenticate_user("missing@example.com", "password"))
        find_user.reset_mock()
        for email, password in (("bad", "password"), ("a@example.com", ""),
                                ("a@example.com", "x" * 129)):
            self.assertIsNone(authenticate_user(email, password))
        find_user.assert_not_called()

    def test_next_redirect_rejects_external_urls(self):
        for target in ("https://example.com", "//example.com", "/\\example.com",
                       "/%2fexample.com", "/%5cexample.com", "/\n/example.com"):
            with self.subTest(target=target):
                self.assertIsNone(safe_next_url(target))
        self.assertEqual(safe_next_url("/dashboard?tab=1"), "/dashboard?tab=1")


@unittest.skipUnless(
    os.environ.get("RUN_AUTH_DB_TESTS") == "1",
    "Set RUN_AUTH_DB_TESTS=1 to run PostgreSQL integration tests.",
)
class AuthenticationDatabaseTests(unittest.TestCase):
    """Run actual routes with a disposable PostgreSQL schema."""

    @classmethod
    def setUpClass(cls):
        uri = os.environ.get("TEST_DATABASE_URL") or database_url()
        if not uri:
            raise RuntimeError("Configure PostgreSQL for US2 tests.")
        cls.schema = f"test_us2_{uuid4().hex}"
        cls.admin_app = create_app({
            "TESTING": True,
            "SECRET_KEY": "test-only-secret",
            "SQLALCHEMY_DATABASE_URI": uri,
        })
        with cls.admin_app.app_context():
            if db.engine.dialect.name != "postgresql":
                raise RuntimeError("US2 integration tests require PostgreSQL.")
            with db.engine.begin() as connection:
                connection.execute(text(f'CREATE SCHEMA "{cls.schema}"'))
        cls.addClassCleanup(cls.drop_schema)
        cls.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "test-only-secret",
            "TEACHER_ACCESS_CODE": "private-test-code",
            "SESSION_COOKIE_SECURE": False,
            "SQLALCHEMY_DATABASE_URI": uri,
            "SQLALCHEMY_ENGINE_OPTIONS": {
                "connect_args": {"options": f"-csearch_path={cls.schema}"},
                "hide_parameters": True,
            },
        })
        with cls.app.app_context():
            db.create_all()
            for role in ("student", "teacher"):
                user = User(name=role.title(), email=f"{role}@example.com",
                            role=role)
                user.set_password("SamplePass123!")
                db.session.add(user)
            db.session.commit()

    @classmethod
    def drop_schema(cls):
        if hasattr(cls, "app"):
            with cls.app.app_context():
                db.engine.dispose()
        with cls.admin_app.app_context():
            with db.engine.begin() as connection:
                connection.execute(text(f'DROP SCHEMA "{cls.schema}" CASCADE'))
            db.engine.dispose()

    def setUp(self):
        self.client = self.app.test_client()

    def csrf(self, path):
        page = self.client.get(path)
        self.assertEqual(page.status_code, 200)
        match = re.search(r'name="csrf_token" value="([^\"]+)"',
                          page.get_data(as_text=True))
        self.assertIsNotNone(match)
        return match.group(1)

    def login(self, email="student@example.com", password="SamplePass123!",
              next_url=""):
        return self.client.post("/login", data={
            "email": email, "password": password,
            "next": next_url, "csrf_token": self.csrf("/login"),
        }, follow_redirects=True)

    def test_student_login_and_session_persist(self):
        response = self.login(email="STUDENT@EXAMPLE.COM")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Welcome, Student!", response.data)
        self.assertIn(b"Student account", response.data)
        self.assertEqual(self.client.get("/dashboard").status_code, 200)
        with self.client.session_transaction() as session:
            self.assertIn("_user_id", session)

    def test_teacher_login_preserves_role(self):
        response = self.login(email="teacher@example.com")
        self.assertIn(b"Teacher account", response.data)

    def test_bad_credentials_leave_user_logged_out(self):
        for email, password in (("student@example.com", "wrong"),
                                ("missing@example.com", "SamplePass123!"),
                                ("student@example.com", "")):
            response = self.login(email=email, password=password)
            self.assertEqual(response.status_code, 401)
            self.assertIn(b"Incorrect email or password", response.data)
            self.assertEqual(self.client.get("/dashboard").status_code, 302)

    def test_logout_clears_access(self):
        self.login()
        response = self.client.post("/logout", data={
            "csrf_token": self.csrf("/dashboard"),
        }, follow_redirects=True)
        self.assertIn(b"You have been logged out", response.data)
        self.assertEqual(self.client.get("/dashboard").status_code, 302)
        with self.client.session_transaction() as session:
            self.assertNotIn("_user_id", session)

    def test_protected_route_redirects_and_local_next_works(self):
        response = self.client.get("/dashboard")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login?next=", response.location)
        response = self.login(next_url="/dashboard")
        self.assertIn(b"Welcome, Student!", response.data)

    def test_external_next_ignored(self):
        response = self.login(next_url="//example.com")
        self.assertIn(b"Welcome, Student!", response.data)

    def test_csrf_and_post_only_logout(self):
        self.assertEqual(self.client.post("/login", data={}).status_code, 400)
        self.login()
        self.assertEqual(self.client.get("/logout").status_code, 405)
        self.assertEqual(self.client.post("/logout", data={}).status_code, 400)
        self.assertEqual(self.client.get("/dashboard").status_code, 200)

    def test_registration_redirects_to_login(self):
        response = self.client.post("/register", data={
            "csrf_token": self.csrf("/register"), "name": "New Student",
            "email": "new@example.com", "password": "SamplePass123!",
            "role": "student",
        })
        self.assertEqual(response.status_code, 303)
        self.assertEqual(response.location, "/login")


if __name__ == "__main__":
    unittest.main()
