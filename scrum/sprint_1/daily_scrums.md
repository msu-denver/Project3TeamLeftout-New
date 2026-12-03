# 12/01/26-14:24

Participants: Soul Martin, Pete Dives, Caine Mayhew, Jose Torres

Pete Dives (Role C)

- Done: Reviewed the README draft PR (#1). Created issues #2 (US3) and #3 (US4). Wrote the US3 post rules (subject list, Question/Discussion post types, title up to 120 characters, message up to 5000 characters, trimmed whitespace). Wrote validate_post() with white-box tests (28 passing, 100% branch coverage). Drafted the US3 sequence diagram and the US3/US4 page templates. Sketched the Post class in PlantUML for the class diagram.
- Next: "US3 Post model and create-post route, then the US4 board and post routes, and connect the templates, once the src/ layout and User model are agreed."
- Blockers: Waiting on the shared setup (folder layout, User model, login). Main branch was not protected because the repo was private.

Soul Martin (Role B)

- Done: Made the repo public. Agreed on the project setup: Flask, Docker Compose, and Postgres, with src/campusboard/ and one blueprint per feature, same as CampusEats. Created the remaining issues. Opened PR #6 (US1: registration) and PR #7 (US2: login/logout) for review. Posted the role breakdown (A-E).
- Next: Add branch protection to main. Transfer the repo to msu-denver.
- Blockers: None.

Caine Mayhew (Role D)

- Claimed role D: US5, US6, class diagram, and Selenium black-box testing.

Jose Torres (Role E)

- Claimed role E: US7, US8, burndown chart, and test coverage report.

Open questions:

- How teacher accounts are created: access code at sign-up, or seeded teacher accounts?

# 12/03/26-10:39

Participants: Ethan Sroka

Ethan Sroka (Role A)

- Done: Claimed role A (Scrum Master). Wrote sprint 1 planning notes and daily scrums. Reviewed and manually tested PR #6 (US1) and PR #7 (US2) locally with Docker. All automated tests passed (9/9 for US1, 20/20 with US2). Left review comments on both (author names in file headers, adding Closes #4 / #5, leftover notes in the instructions files).
- Next: Approve PRs #6 and #7 once repo access is granted (#6 must merge first). Clean up the GitHub board. Let Pete know the US4 board route should be named posts.board so login redirects to it. Check main branch protection and that the instructor is a collaborator.
- Blockers: Waiting on a new repo invitation from Soul (the first one expired), so nothing can be pushed or approved yet.

Decisions:

- Teacher accounts are created with an access code at sign-up (implemented in PR #6). This answers the open question from 12/01.
