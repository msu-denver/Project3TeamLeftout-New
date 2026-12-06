# US1 — User registration

This change adds the first application files to the uploaded repository snapshot. It does not replace the assignment README, Scrum notes or UML placeholders. Login and logout are not part of this change.

## Run it locally

Install and start Docker Desktop (or Docker Engine with Compose). From the repository root, copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

On macOS/Linux use `cp .env.example .env` instead. Fill in `POSTGRES_PASSWORD`, `SECRET_KEY` and `TEACHER_ACCESS_CODE` with private values. Generate a different random value for each secret, for example with `python -c "import secrets; print(secrets.token_hex(32))"`. Share only the teacher code with authorized testers, privately. Do not commit `.env`. The access code is a class-project invitation mechanism, not proof of an actual teaching position; rotate it if it is shared outside the team.

```bash
docker compose up --build
```

Open http://127.0.0.1:5000/register. To change the port, set `WEB_PORT` in `.env`. PostgreSQL is not exposed on a host port. `docker compose down` stops the app and preserves the named database volume. Do not use `down -v` on data you want to retain. PostgreSQL credentials are set on first initialization of its volume; simply changing the password in `.env` does not change an existing database account.

## Check the story

| Check | Expected result |
| --- | --- |
| Submit a valid student registration | Success message; database contains the new student |
| Reuse the same email (including different capitalization) | Duplicate-email error; no second account |
| Leave a required field empty, enter a malformed email or use a short password | Registration rejected |
| Register as a teacher using the configured access code | Account saved with role `teacher` |
| Try a teacher registration without the correct code | Error; no account created |
| Inspect the user record | `password_hash` is not the plaintext password; role and creation timestamp are saved |

The app redirects to the public home page after registration. US2 will replace this with the appropriate login flow. No demo users or default passwords are seeded in US1; create your own test accounts using the registration form.

## Automated tests

Run the three database-free validation tests in the running web container:

```bash
docker compose exec web python -m unittest discover -s tests -v
```

Run the full suite (including six PostgreSQL integration tests):

```bash
docker compose exec -e RUN_REGISTRATION_DB_TESTS=1 web python -m unittest discover -s tests -v
```

The integration tests create and remove their own uniquely named PostgreSQL schema, not the application's `users` table. For extra separation you can use a disposable Compose project and different `WEB_PORT`. Tests require database schema creation permission. A separate `TEST_DATABASE_URL` is also supported (use `postgresql+psycopg://...`). No SQLite substitute is used. These are US1 tests, not substitutes for the assignment's required white-box and black-box tests of non-authentication stories.

## Shared files for the team

- `src/campusboard/__init__.py`: `create_app` factory and `init-db` CLI command; register future feature blueprints here.
- `extensions.py`: import `db`, `login_manager`, and `csrf` from this shared module. CSRF protection is enabled globally; future POST forms need `{{ csrf_token() }}` (or a Flask-WTF form token). AJAX POSTs can send `X-CSRFToken`.
- `models.py`: shared `User` model (`users` table), fields `id`, `name`, `email`, `password_hash`, `role`, and `created_at`. Import `User` from `src.campusboard.models`. The role is a string, exactly `student` or `teacher`. Future foreign keys can use `users.id`.
- `auth.py`: authentication blueprint (`auth`), currently only `auth.register` at `/register`. `UserMixin`, password verification and the user loader are ready for US2. US2 will set `login_manager.login_view`, add `auth.login` and logout, and handle sessions and protected pages. Future features can use Flask-Login's `current_user` and `login_required` once US2 is merged.
- `main.py`: public `main.index` at `/`.
- `services/registration.py`: registration validation and business rules. `repositories/users.py`: persistence and duplicate email handling.
- `templates/base.html` and `static/css/site.css`: shared layout and styles. Templates can extend `base.html` and override `title`, `content`, `nav_items`, `extra_head` and `extra_scripts`.

Startup creates missing tables but does not migrate existing schemas. Coordinate model changes with the team; use migrations when the shared schema evolves. The app binds locally for development; if deployed with HTTPS later, enable secure cookies and review deployment/security settings, including rate limiting for authentication and access-code attempts.

## Before opening the PR

Confirm the author names in source headers and replace the team placeholder with your own name as required by the assignment. Dependency versions are pinned but still need an actual install/build verification. Run the tests and record the actual outcomes, rather than marking them passed in advance. Commit only the files relevant to US1, and open a PR into `dev` (not `main`).
