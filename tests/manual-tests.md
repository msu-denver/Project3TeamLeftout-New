# CampusBoard – Manual Testing

This file records the manual acceptance tests for our user stories. Fill in the tester, date, actual result, and Pass/Fail after running each test. Leave tests that have not been run blank. If a test depends on a feature that is not ready yet, mark it Blocked and explain why in the notes.

## Test setup

- Branch / commit tested: fresh clone of `dev` at `3a522ec` (US1–US8, including US7 #32) with #38 (`84f1a63`, teacher answer message) merged in locally
- Browser: Librewolf (or Firefox)
- Run by: Pete Dives, 12/06/2026, about 5:10–6:25 pm (MST)
- Start Docker Desktop and run `docker compose up --build` from the repository.
- Open http://localhost:5000 (use your configured port if different).
- Use disposable test accounts with unique email addresses and passwords of at least 8 characters. Keep real passwords, access codes, and `.env` values out of this file.
- Register a student and a teacher for the login tests. Use the teacher access code from your local `.env` file.
- Log out before attempting a new registration or testing an invalid login.

## US1 – Register an account

As a user, I want to register an account so that I can access the message board.

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| US1-01 / AC1 | Open `/register`, enter a valid name, unused email, and valid password. Select Student and submit. | Student account is created, a success message appears, and the user is redirected to login (with US2 installed). | Pete Dives | 2026-12-06 | Created; "Your account was created successfully." and sent to Log in (checklist 1). | Pass |
| US1-02 / AC2 | Try registering again with the same email used in US1-01. | Duplicate email error appears. No second account is created. | Pete Dives | 2026-12-06 | Duplicate email error; no second account. The password field is cleared (checklist 2). | Pass |
| US1-03 / AC2 | Leave the name, email, or password blank, one at a time, and try submitting the form. | Each incomplete submission is rejected by the form or server. No account is created. | Pete Dives | 2026-12-06 | Each blank field blocked by the browser ("Please fill out this field"); no account created (checklist 25). | Pass |
| US1-04 / AC1–2 | Enter an invalid email address such as `not-an-email` and otherwise valid information. Submit. | Invalid email is rejected. No account is created. | Pete Dives | 2026-12-06 | `not-an-email` blocked by the browser ("Please enter an email address"); nothing submitted (checklist 3). | Pass |
| US1-05 / AC1–2 | Enter valid information but use a password shorter than 8 characters. Submit. | Short password is rejected. No account is created. | Pete Dives | 2026-12-06 | A 3-character password is blocked by the browser ("Please use at least 8 characters"); nothing submitted (checklist 3). | Pass |
| US1-06 / AC3 | Register a new account as Teacher using the correct access code. Log in with that account. | Teacher account is created. The account is identified as a teacher. | Pete Dives | 2026-12-06 | Teacher account created with the correct code; as a teacher there is no New post link (checklist 4, 10). | Pass |
| US1-07 / AC3 | Register as Teacher with an incorrect access code and an unused email. | An error appears and no teacher account is created. | Pete Dives | 2026-12-06 | "Please enter a valid teacher access code." shown in red; no account created; password cleared (checklist 4). | Pass |
| US1-08 / AC3 | Select Teacher, leave the access code blank, and attempt registration. | Registration is rejected. No teacher account is created. | Pete Dives | 2026-12-06 | Blank access code blocked by the browser ("Please fill out this field"); no account created (checklist 26). | Pass |
| US1-09 / AC3 | Check the saved student and teacher accounts using the database check below. | Each account has the correct role and its password is stored as a hash, not plain text. | Pete Dives | 2026-12-06 | Database check: alice and bob `student`, teacher `teacher`, all three `hash_format_ok` = `t` (checklist 30). | Pass |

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

In Windows PowerShell 5.1, the command above loses its inner quotes. Pipe the SQL in instead, from the repository folder:

```powershell
"SELECT email, role, (password_hash LIKE 'scrypt:%' OR password_hash LIKE 'pbkdf2:%') AS hash_format_ok FROM users WHERE email IN ('student-test@example.com', 'teacher-test@example.com');" | docker compose exec -T db sh -c 'psql -U $POSTGRES_USER -d $POSTGRES_DB'
```

Both accounts should appear with their correct roles and `hash_format_ok` equal to `t`. For these disposable accounts, also confirm that the stored value is not the original password without copying the hash or password into the report. Successful login in US2 provides an additional check that password verification works. Type `\q` to exit PostgreSQL. Do not include credentials or password hashes in the test results.

## US2 – Log in and log out

As a user, I want to log in and out so that I can securely access my account.

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| US2-01 / AC1 | Open `/login` and enter the registered student's correct email and password. | Login succeeds. The student can access the protected landing page and sees their account information. | Pete Dives | 2026-12-06 | "You are now logged in."; My account shows a student account (checklist 6). | Pass |
| US2-02 / AC1 | Log out, then log in with the registered teacher's correct email and password. | Login succeeds. The teacher can access the protected landing page and is identified as a teacher. | Pete Dives | 2026-12-06 | Logged in as the teacher for checklist 10 and 15–16; My account greets the teacher (checklist 24). | Pass |
| US2-03 / AC2 | While logged out, enter a registered email with an incorrect password. | An incorrect email or password error appears. The user remains logged out. | Pete Dives | 2026-12-06 | "Incorrect email or password."; still logged out (checklist 5). | Pass |
| US2-04 / AC2 | Enter an email that has never been registered and a password. Submit. | Login is rejected with an error. The user remains logged out. | Pete Dives | 2026-12-06 | "Incorrect email or password."; still logged out (checklist 27). | Pass |
| US2-05 / AC2 | Leave the email or password blank, one at a time, and attempt login. | Incomplete login is rejected. No authenticated session is created. | Pete Dives | 2026-12-06 | Each blank field blocked by the browser ("Please fill out this field"); not logged in (checklist 28). | Pass |
| US2-06 / AC1 | Log in successfully, refresh the protected page, and navigate to it again. | The user stays logged in and can still access the protected page. | Pete Dives | 2026-12-06 | Refreshed My account (Ctrl + R), then Message board and back; stayed logged in (checklist 29). | Pass |
| US2-07 / AC3 | Open `/dashboard` directly while logged out. | The user is redirected to login and cannot access the protected page. | Pete Dives | 2026-12-06 | Sent to Log in with "Please log in to continue." (checklist 7). | Pass |
| US2-08 / AC3 | Log in, click Log out, then open `/dashboard` directly or refresh the previous protected page. | The session ends, the user returns to login, and protected pages require login again. | Pete Dives | 2026-12-06 | "You have been logged out.", then `/dashboard` sends you to Log in (checklist 7). | Pass |
| US2-09 / AC1, AC3 | After US4 is merged, log in as a student and then as a teacher. Log out and attempt to open the actual board URL directly. | Both account types can access the real message board after login. Logged-out users are redirected to login. | Pete Dives | 2026-12-06 | Student and teacher both reach the message board after login (checklist 10, 24). The logged-out `/posts` redirect was not repeated in this run. | Pass |

**Integration note:** US2 currently uses `/dashboard` as a temporary protected page until the US4 message board is available. If US4 has not been merged yet, record US2-09 as Blocked and retest it after integration. Do not mark the actual message board acceptance criterion complete based only on the temporary dashboard.

## US3 – Create posts

As a student, I want to create posts so that I can ask questions or start discussions.

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| US3-01 / AC2 | As a student, open **New post**, leave the title empty and submit. | Errors are shown, the post is not saved, and the entered values stay. | Pete Dives | 2026-12-06 | Errors shown in red; not saved; message, subject and post type kept (checklist 8). | Pass |
| US3-02 / AC1 | Create a Question post with subject Exams. | "Your post was published." with a time in MST. | Pete Dives | 2026-12-06 | As expected (checklist 9). | Pass |
| US3-03 / AC3 | As a teacher, look for **New post**, then open `/posts/new`. | No New post link; `/posts/new` is Forbidden (403). | Pete Dives | 2026-12-06 | As expected (checklist 10). | Pass |

## US4 – Browse posts

As a user, I want to browse posts so that I can find questions and discussions.

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| US4-01 / AC1 | Create a second post (Discussion, Projects). | The newest post appears above the older one on the board. | Pete Dives | 2026-12-06 | As expected (checklist 11). | Pass |
| US4-02 / AC2 | Open a post, then open `/posts/99999`. | Title, type, subject, author and time are shown; the missing post is Not Found (404). | Pete Dives | 2026-12-06 | As expected (checklist 12). | Pass |

## US5 – Comment and reply

As a user, I want to comment on posts so that I can join the conversation.

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| US5-01 / AC2 | On a post, click **Post Comment** with an empty box. | "Comment cannot be empty." and nothing is saved. | Pete Dives | 2026-12-06 | As expected, as Student B (checklist 13). With no replies, the page shows "No replies yet. Be the first to reply!" | Pass |
| US5-02 / AC1 | Add a comment. | "Your comment was added." and it shows under Replies with the author and time. | Pete Dives | 2026-12-06 | As expected, as Student B (checklist 14). | Pass |

## US6 – Answer student questions

As a teacher, I want to answer student questions so that I can help students understand the material.

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| US6-01 / AC1 | As a teacher, open a Question post and use **Post as teacher answer**. | "Teacher answer has been added."; the reply has the Teacher answer badge and is listed first. | Pete Dives | 2026-12-06 | As expected (checklist 15). Includes the #38 message fix. | Pass |
| US6-02 / AC3 | As a teacher, open a Discussion post. | No teacher answer button; a normal comment still works. | Pete Dives | 2026-12-06 | As expected; the normal comment shows the teacher's name without a badge (checklist 16). | Pass |
| US6-03 / AC2 | As a student, open a Question post. | No teacher answer button. | Pete Dives | 2026-12-06 | As expected (checklist 17). | Pass |

## US7 – Edit and delete own posts (optional)

As a student, I want to edit or delete my own posts so that I can fix mistakes.

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| US7-01 / AC1 | As the author, **Edit post**, change the title and save. | "Your changes were saved." and the new title shows. | Pete Dives | 2026-12-06 | As expected (checklist 18). | Pass |
| US7-02 / AC2 | **Delete post**, try **Cancel**, then confirm. | A confirmation page; Cancel keeps the post; confirming shows "Post deleted." and removes it. | Pete Dives | 2026-12-06 | As expected (checklist 19). | Pass |
| US7-03 / AC3 | As another student, open the post, then `/posts/<id>/edit`. | No Edit/Delete links; the edit URL is Forbidden (403). | Pete Dives | 2026-12-06 | As expected (checklist 20). | Pass |

## US8 – Filter posts by subject (optional)

As a user, I want to filter posts by subject so that I can find relevant posts.

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| US8-01 / AC1 | With posts in different subjects, pick a **Subject** and click **Filter**. | Only that subject's posts are shown. | Pete Dives | 2026-12-06 | As expected, with Assignments and Exams posts from Student B (checklist 21). **Clear filter** also brings back all posts. | Pass |
| US8-02 / AC2 | Pick **All subjects**. | Every post is shown again. | Pete Dives | 2026-12-06 | As expected (checklist 22). | Pass |

## General checks

| Test ID / AC | Test steps | Expected result | Tester | Date | Actual result / notes | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| GEN-01 | Put `<b>hi</b>` in a post title and in a comment. | Both show as plain text. | Pete Dives | 2026-12-06 | As expected, as Student B on a new post and on a comment on Student A's post (checklist 23). | Pass |
| GEN-02 | Use **Message board** and **My account** as each account. | Both links work for students and the teacher. | Pete Dives | 2026-12-06 | As expected; both pages greet the logged-in user ("Welcome, …!"), and **Go to the message board** works (checklist 24). | Pass |

## How the 12-06 run was set up

Claude Opus 5.5 cloned the repository into a throwaway folder, merged #38 into its local `dev` (US7 #32 was already on `dev`), and removed the clone's remote so nothing could be pushed from it. It followed only the README's Deployment steps (`cp .env.example .env`, filled in the three empty values with generated test values, `docker compose up --build -d`), checked that the pages load, the logs have no errors and the US6 column exists, and ran a scripted end-to-end pre-check through the running server (30/30 checks across US1–US8). The script used its own accounts and deleted its posts. Pete then ran these tests by hand in the browser with three test accounts (two students and a teacher). Only Pete's browser results are recorded above.

Pete's own checklist from this run, with his step-by-step notes and observations, is in [`manual-test-checklist-2026-12-06.md`](manual-test-checklist-2026-12-06.md). The checklist step numbers in the tables above refer to it.

## Test summary

| User story | Passed | Failed | Blocked | Notes |
| --- | --- | --- | --- | --- |
| US1 | 9 | 0 | 0 | Blank fields, a short password and a bad email are blocked by the browser's form checks before reaching the server. |
| US2 | 9 | 0 | 0 | |
| US3 | 3 | 0 | 0 | |
| US4 | 2 | 0 | 0 | |
| US5 | 2 | 0 | 0 | |
| US6 | 3 | 0 | 0 | Run with #38 merged in. |
| US7 | 3 | 0 | 0 | |
| US8 | 2 | 0 | 0 | |

These manual tests document the acceptance criteria for US1–US8. They do not replace the assignment's required white-box and black-box tests, which must cover functionality other than registration or authentication.
