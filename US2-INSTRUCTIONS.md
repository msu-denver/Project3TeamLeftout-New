# US2: Login and logout

This builds on US1, using the same User model, PostgreSQL database, Flask-Login,
Docker Compose and environment settings. No database migration is needed for
this change. Existing accounts can log in using their registration passwords.

## Run and test

Keep the existing `.env` file. From the repository root, run:

```bash
docker compose up --build
```

Open http://127.0.0.1:5000/login (or your configured WEB_PORT).

- Register an account if you do not already have one.
- Log in with its email and password. The protected `/dashboard` page shows
  the account name and role until US4 is integrated.
- Try a wrong password and an unknown email; both show the same error.
- Log out, then revisit `/dashboard`; the app sends you back to login.
- Repeat with a verified teacher account.

In a second terminal run the US1 and US2 test suites:

```bash
docker compose exec -e RUN_REGISTRATION_DB_TESTS=1 -e RUN_AUTH_DB_TESTS=1 web python -m unittest discover -s tests -v
```

The PostgreSQL suites use separate disposable schemas. Tests in this change
were syntax-checked but not run in a live Flask/PostgreSQL environment.

## Integration for other stories

Use `from flask_login import login_required, current_user` on feature routes.
`current_user.id`, `current_user.name` and `current_user.role` come from the
existing User model. Check roles on the server for teacher/student-only
operations. Use the shared `db` from `extensions.py` and register new blueprints
in the app factory. Include a CSRF token in POST forms.

The login redirect uses `posts.board` when that endpoint exists. Agree on that
endpoint with the US4 owner, or update `board_url()` in `auth.py` if another name
is used. The protected `/dashboard` fallback does not implement US4. Once US4
is integrated, verify that successful login opens the actual board.

The assignment's required white-box and black-box tests must cover a feature
other than registration or authentication; these US2 tests are supplementary.
