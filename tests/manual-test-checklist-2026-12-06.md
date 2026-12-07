# CampusBoard Final Smoke Test Checklist (12-06-2026)

*A copy of Pete Dives's own checklist notes from the 12-06 browser run, kept with the tests. The results table is in [`manual-tests.md`](manual-tests.md). Test passwords and local folder paths are left out.*

Pete's own browser run of **all eight stories (US1–US8)** on a fresh clone, set up the way a grader would from the README's Deployment steps. **These results are the ones that count**; Claude's checks were only a pre-check: pages load, no errors in the logs, the US6 column is in the database, and a scripted end-to-end run through the real server passed **30/30** checks across US1–US8 (5:30 PM). That run used its own `smoke-…@msudenver.edu` accounts and deleted the posts it made, so the board starts empty. Covers issue #19 (Final Manual Tests).

**How the clone was made (for the final tests PR):** Claude Opus 5.5 cloned the team repo into a throwaway scratchpad folder, merged #32 (already on `dev`) and #38 into its local `dev`, then **removed the remote** so nothing could be pushed. It followed only the README's Deployment steps (`cp .env.example .env`, filled the 3 empty values with generated test values, `docker compose up --build -d`), smoke-checked the pages, logs and schema, and ran the 30-check scripted end-to-end test. Pete then ran this checklist in the browser.

- **App:** http://localhost:5000 (Docker project `smoke-clone`, started by Claude)
- **Code tested:** fresh clone of `dev` at `3a522ec` (includes #32 US7, merged 5:08 pm) + #38 (teacher answer message fix, not yet merged) = local `b3cac8a`. The clone has **no remote**, so nothing can be pushed from it.
- **Clone folder:** a throwaway folder outside the team repo
- **Teacher access code:** the `TEACHER_ACCESS_CODE` line in that folder's `.env`. It's a throwaway test value, not copied here.
- **Date / time run:** 12/06/2026 / ~5:10pm -6:25pm

## Test accounts
Test-only accounts in a throwaway database. Test-only passwords (8+ characters), not recorded here.

| Role | Name | Email |
| --------- | ------- | --------------------- |
| Student A | alice | alice@msudenver.edu |
| Student B | bob | bob@msudenver.edu |
| Teacher | teacher | teacher@msudenver.edu |

## Checklist

### US1 – Register an account
- [x] 1. Register **Student A** → "Your account was created successfully." and you're sent to **Log in**. ✅ 2026-12-06
- [x] 2. Register again with Student A's email → a duplicate email error; no second account. ✅ 2026-12-06
	- Password gets cleared too (not an issue)
- [x] 3. Register with a password under 8 characters, then with `not-an-email` as the email → both rejected. ✅ 2026-12-06
	- On bob student: A password under 8 characters gets a browser prompt saying "Please use at least 8 characters (you are currently using 3 characters)." An email without the @ (or entering in not-an-email in the email field) also gets a browser prompt saying "Please enter an email address" Both get rejected and nothing clears automatically, nor will the page refresh.
- [x] 4. Register a **Teacher** with a wrong access code → error, no account. Then with the right code → account created. ✅ 2026-12-06
	- Entering a wrong access code gives the red error message "Please enter a valid teacher access code." at the top of the account creation box. No account created. Password gets cleared too.

### US2 – Log in and log out
- [x] 5. Log in as Student A with a wrong password → "Incorrect email or password."; still logged out. ✅ 2026-12-06
- [x] 6. Log in as Student A correctly → "You are now logged in."; **My account** shows a student account. ✅ 2026-12-06
- [x] 7. Log out → "You have been logged out."; then open `/dashboard` → sent to **Log in**. ✅ 2026-12-06
	- Opening /dashboard sends you back to the log in page with a red "Please log in to continue." message 

### US3 – Create posts
- [x] 8. As Student A, **New post** with an empty title → errors shown, the post isn't saved, your text is still there. ✅ 2026-12-06
	- When entering an empty title, errors show in red, the post isn't saved, the text for message, along with subject and post type selections are still there too.
- [x] 9. Make a **Question** post (subject Exams) → "Your post was published." with a time in MST. ✅ 2026-12-06
- [x] 10. As the Teacher, there's **no New post** link, and `/posts/new` shows **Forbidden** (403). ✅ 2026-12-06

### US4 – Browse posts
- [x] 11. As Student A, make a second post (**Discussion**, subject Projects) → it appears **above** the first on the board. ✅ 2026-12-06
- [x] 12. Open a post → title, type, subject, author and time are shown. `/posts/99999` → **Not Found** (404). ✅ 2026-12-06

### US5 – Comment and reply
- [x] 13. On the Question post, click **Post Comment** with an empty box → "Comment cannot be empty."; nothing saved. ✅ 2026-12-06
- [x] 14. Add a comment → "Your comment was added." and it shows under **Replies** with your name and a time. ✅ 2026-12-06
	- Done both 13 and 14 for US5 as student B (bob).
	- When there's no replies for a post, under the Replies header, it says "No replies yet. Be the first to reply!"

### US6 – Answer student questions
- [x] 15. As the Teacher, open the **Question** post → there's a **Post as teacher answer** button. Use it → **"Teacher answer has been added."**, and the reply has the **Teacher answer** badge and sits at the top of Replies. *(This is the message #38 fixes.)* ✅ 2026-12-06
- [x] 16. As the Teacher, open the **Discussion** post → no teacher answer button; a normal comment still works. ✅ 2026-12-06
	- No teacher badge for replies, just the name.
- [x] 17. As Student A, the Question post shows **no** teacher answer button. ✅ 2026-12-06

### US7 – Edit and delete own posts (optional)
- [x] 18. As Student A, open your post → **Edit post**, change the title, save → "Your changes were saved." and the new title shows. ✅ 2026-12-06
- [x] 19. **Delete post** → a confirmation page; **Cancel** keeps the post; confirming → "Post deleted." and it's gone from the board. ✅ 2026-12-06
- [x] 20. Register and log in as **Student B**, open Student A's remaining post → no Edit/Delete; typing `/posts/<id>/edit` in the address bar → **Forbidden** (403). ✅ 2026-12-06

### US8 – Filter posts by subject (optional)
- [x] 21. Make posts in two different subjects (as Student B, or reuse the ones left), then on the board pick a **Subject** and click **Filter** → only that subject's posts show. ✅ 2026-12-06
	- As student B (bob), I made an assignment and exam questions. 
	- "Clear filter" clears the filter and brings back all the posts.
- [x] 22. Pick **All subjects** → every post shows again. ✅ 2026-12-06

### General
- [x] 23. Put `<b>hi</b>` in a post title and in a comment → both show as plain text, not bold. ✅ 2026-12-06
	- Did this as student B (bob) on both on a new post and for a comment on student A's (alice) discussion post.
- [x] 24. **Message board** and **My account** links work for all three accounts. ✅ 2026-12-06
	- For all three: It works, and greets whoever is logged in both the My account and Message board (under the Message board header) pages as "Welcome, (name of who's logged in)!"
	- Also the Go to the message board link in the My account page also works for all three.

### Extra US1/US2 checks (rows from `tests/manual-tests.md` the main run didn't cover)
Log out before each one unless it says otherwise.
- [x] 25. **US1-03:** On `/register`, leave **name**, then **email**, then **password** blank (one at a time, the rest filled in) and submit → each is rejected; no account created. ✅ 2026-12-06
	- Web browser prompt saying to "Please fill out this field" for each.
- [x] 26. **US1-08:** Register with **Teacher** selected and the access code **left blank** (new email, e.g. `teacher2@msudenver.edu`) → rejected; no account created. ✅ 2026-12-06
	- Same web browser prompt saying to "Please fill out this field"
- [x] 27. **US2-04:** On `/login`, use an email that was never registered (e.g. `nobody@msudenver.edu`) with any password → "Incorrect email or password."; still logged out. ✅ 2026-12-06
- [x] 28. **US2-05:** On `/login`, leave **email**, then **password** blank (one at a time) → rejected; not logged in. ✅ 2026-12-06
	- Same web browser "Please fill out this field" prompt for both
- [x] 29. **US2-06:** Log in as alice, open **My account**, press **Fn + F5 (or Ctrl + R)** to refresh, then click **Message board** and back to **My account** → still logged in the whole time. ✅ 2026-12-06
- [x] 30. **US1-09 (database check):** in a new PowerShell window, run the two commands in the box below. Expected: 3 rows (alice and bob `student`, teacher `teacher`), each with `hash_format_ok` = `t`. Don't copy any hashes here, just the result. ✅ 2026-12-06

```powershell
cd <clone folder>
"SELECT email, role, (password_hash LIKE 'scrypt:%' OR password_hash LIKE 'pbkdf2:%') AS hash_format_ok FROM users WHERE email IN ('alice@msudenver.edu', 'bob@msudenver.edu', 'teacher@msudenver.edu');" | docker compose exec -T db sh -c 'psql -U $POSTGRES_USER -d $POSTGRES_DB'
```

Output in powershell for test #30 on US1-09 (database check):
```Powershell output

         email         |  role   | hash_format_ok
-----------------------+---------+----------------
 alice@msudenver.edu   | student | t
 bob@msudenver.edu     | student | t
 teacher@msudenver.edu | teacher | t
(3 rows)

```
## Notes / failures
Notes/observations listed as bullet points under the test checklist items.
