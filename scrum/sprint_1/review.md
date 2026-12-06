Date/Time: 12/05/26

Participants: Soul Martin, Pete Dives, Caine Mayhew, Jose Torres, Ethan Sroka (held asynchronously in Discord and on GitHub)

Sprint goal: Get registration, login/logout, creating posts, and browsing posts working (US1-US4, 14 points).

Result: We hit the goal! All 14 planned points are done.

What we finished:

- US1: Register an account (#8, 3 pts), merged in PR #2. Students and teachers can sign up, duplicate emails get caught (even with different capitals), passwords are saved as hashes, and teachers need an access code.
- US2: Log in and out (#9, 3 pts), merged in PR #1. Login and logout work, and pages that need an account send you to the login page. A wrong password and an unknown email show the same error.
- US3: Create posts (#6, 5 pts) and US4: Browse posts (#7, 3 pts), merged in PR #25. Students can make posts with a subject and post type, and anyone logged in can browse the board (newest first) and open a post.
- The US3 sequence diagram (#15) and white-box test (#17) went in with PR #25 too.
- The shared setup is in place: the Flask app in src/campusboard/, Docker Compose with Postgres, and separate route/service/repository layers.
- The README draft (PR #3) and manual test setup (PR #4) also got merged.

Demo and testing:

- Ethan tested US1 and US2 locally in Docker (signing up, the teacher code, duplicate emails, login, logout, and protected pages), and all 20 automated tests passed.
- Pete ran everything on the merged US1-US4 code: 56/56 tests passed, the US3/US4 files have 100% coverage, and a browser run passed 9/9.

What's carrying over to Sprint 2:

- Class diagram (PR #5): approved, just needs to be merged.
- Use case diagram (#14): not started yet.
- Sprint 1 release (#21): merging dev into main, planned for 12/06 around noon.
- Burndown chart (#23): there's a draft in PR #26.
- The instructor still needs to be added as a collaborator on the new repo.

Board cleanup:

- US1 (#8) and US2 (#9) are merged but still open since their PRs didn't have "Closes" in them. We should close those and move them to Done.
