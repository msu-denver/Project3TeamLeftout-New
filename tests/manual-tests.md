# CampusBoard – Manual Testing

This file records the manual acceptance tests for our user stories. Fill in the tester, date, actual result, and Pass/Fail after running each test. Leave tests that have not been run blank. If a test depends on a feature that is not ready yet, mark it Blocked and explain why in the notes.

## Test setup

- Branch / commit tested: 
- Browser: 
- Start Docker Desktop and run `docker compose up --build` from the repository.
- Open http://localhost:5000 (use your configured port if different).
- Use disposable test accounts with unique email addresses and passwords of at least 8 characters. Keep real passwords, access codes, and `.env` values out of this file.
- Register a student and a teacher for the login tests. Use the teacher access code from your local `.env` file.
- Log out before attempting a new registration or testing an invalid login.

## US1 – Register an account

As a user, I want to register an account so that I can access the message board.

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| US1-01 / AC1 | Open `/register`, enter a valid name, unused email, and valid password. Select Student and submit. | Student account is created, a success message appears, and the user is redirected to login (with US2 installed). | | | | |
| US1-02 / AC2 | Try registering again with the same email used in US1-01. | Duplicate email error appears. No second account is created. | | | | |
| US1-03 / AC2 | Leave the name, email, or password blank, one at a time, and try submitting the form. | Each incomplete submission is rejected by the form or server. No account is created. | | | | |
| US1-04 / AC1–2 | Enter an invalid email address such as `not-an-email` and otherwise valid information. Submit. | Invalid email is rejected. No account is created. | | | | |
| US1-05 / AC1–2 | Enter valid information but use a password shorter than 8 characters. Submit. | Short password is rejected. No account is created. | | | | |
| US1-06 / AC3 | Register a new account as Teacher using the correct access code. Log in with that account. | Teacher account is created. The account is identified as a teacher. | | | | |
| US1-07 / AC3 | Register as Teacher with an incorrect access code and an unused email. | An error appears and no teacher account is created. | | | | |
| US1-08 / AC3 | Select Teacher, leave the access code blank, and attempt registration. | Registration is rejected. No teacher account is created. | | | | |
| US1-09 / AC3 | Check the saved student and teacher accounts using the database check below. | Each account has the correct role and its password is stored as a hash, not plain text. | | | | |

### Manual database check (US1-09)

The password storage requirement cannot be verified through the browser alone. With Docker running, open a second terminal:

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

Run the following SQL, replacing the example emails with the disposable accounts used above:

```sql
SELECT email, role,
       (password_hash LIKE 'scrypt:%' OR password_hash LIKE 'pbkdf2:%')
           AS hash_format_ok
FROM users
WHERE email IN ('student-test@example.com', 'teacher-test@example.com');
```

Both accounts should appear with their correct roles and `hash_format_ok` equal to `t`. For these disposable accounts, also confirm that the stored value is not the original password without copying the hash or password into the report. Successful login in US2 provides an additional check that password verification works. Type `\q` to exit PostgreSQL. Do not include credentials or password hashes in the test results.

## US2 – Log in and log out

As a user, I want to log in and out so that I can securely access my account.

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| US2-01 / AC1 | Open `/login` and enter the registered student's correct email and password. | Login succeeds. The student can access the protected landing page and sees their account information. | | | | |
| US2-02 / AC1 | Log out, then log in with the registered teacher's correct email and password. | Login succeeds. The teacher can access the protected landing page and is identified as a teacher. | | | | |
| US2-03 / AC2 | While logged out, enter a registered email with an incorrect password. | An incorrect email or password error appears. The user remains logged out. | | | | |
| US2-04 / AC2 | Enter an email that has never been registered and a password. Submit. | Login is rejected with an error. The user remains logged out. | | | | |
| US2-05 / AC2 | Leave the email or password blank, one at a time, and attempt login. | Incomplete login is rejected. No authenticated session is created. | | | | |
| US2-06 / AC1 | Log in successfully, refresh the protected page, and navigate to it again. | The user stays logged in and can still access the protected page. | | | | |
| US2-07 / AC3 | Open `/dashboard` directly while logged out. | The user is redirected to login and cannot access the protected page. | | | | |
| US2-08 / AC3 | Log in, click Log out, then open `/dashboard` directly or refresh the previous protected page. | The session ends, the user returns to login, and protected pages require login again. | | | | |
| US2-09 / AC1, AC3 | After US4 is merged, log in as a student and then as a teacher. Log out and attempt to open the actual board URL directly. | Both account types can access the real message board after login. Logged-out users are redirected to login. | | | | |

**Integration note:** US2 currently uses `/dashboard` as a temporary protected page until the US4 message board is available. If US4 has not been merged yet, record US2-09 as Blocked and retest it after integration. Do not mark the actual message board acceptance criterion complete based only on the temporary dashboard.

## Test summary

| User story | Passed | Failed | Blocked | Notes |
| --- | --- | --- | --- | --- |
| US1 | | | | |
| US2 | | | | |

These manual tests document US1 and US2 acceptance criteria. They do not replace the assignment's required white-box and black-box tests, which must cover functionality other than registration or authentication.
