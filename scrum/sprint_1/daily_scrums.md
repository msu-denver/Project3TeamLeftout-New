Note: On 12/05/26 the team moved to a new repository (xsoul279/Project3TeamLeftout-New). Issue and PR numbers below were updated to match the new repository. Everything else is as written on each day.

# 12/01/26-14:24

Participants: Soul Martin, Pete Dives, Caine Mayhew, Jose Torres

Pete Dives (Role C)

- Done: Reviewed the README draft PR (#3). Created issues #6 (US3) and #7 (US4). Wrote the US3 post rules (subject list, Question/Discussion post types, title up to 120 characters, message up to 5000 characters, trimmed whitespace). Wrote validate_post() with white-box tests (28 passing, 100% branch coverage). Drafted the US3 sequence diagram and the US3/US4 page templates. Sketched the Post class in PlantUML for the class diagram.
- Next: "US3 Post model and create-post route, then the US4 board and post routes, and connect the templates, once the src/ layout and User model are agreed."
- Blockers: Waiting on the shared setup (folder layout, User model, login). Main branch was not protected because the repo was private.

Soul Martin (Role B)

- Done: Made the repo public. Agreed on the project setup: Flask, Docker Compose, and Postgres, with src/campusboard/ and one blueprint per feature, same as CampusEats. Created the remaining issues. Opened PR #2 (US1: registration) and PR #1 (US2: login/logout) for review. Posted the role breakdown (A-E).
- Next: Add branch protection to main. Transfer the repo to msu-denver.
- Blockers: None.

Caine Mayhew (Role D)

- Claimed role D: US5, US6, class diagram, and Selenium black-box testing.

Jose Torres (Role E)

- Claimed role E: US7, US8, burndown chart, and test coverage report.

Open questions:

- How teacher accounts are created: access code at sign-up, or seeded teacher accounts?

# 12/03/26-10:39

Participants: Ethan Sroka, Soul Martin, Pete Dives

Ethan Sroka (Role A)

- Done: Claimed role A (Scrum Master). Wrote sprint 1 planning notes and daily scrums. Reviewed and manually tested PR #2 (US1) and PR #1 (US2) locally with Docker. All automated tests passed (9/9 for US1, 20/20 with US2). Left review comments on both (author names in file headers, adding Closes #8 / #9, leftover notes in the instructions files).
- Next: Approve PRs #2 (US1) and #1 (US2) (US1 must merge first). Clean up the GitHub board. Let Pete know the US4 board route should be named posts.board so login redirects to it. Check main branch protection and that the instructor is a collaborator.
- Blockers: Waiting on a repo re-invite from Soul.

Soul Martin (Role B)

- Done: Reviewed Ethan's feedback on PR #2 (US1) and PR #1 (US2).
- Next: Re-add Ethan to the repo. Add names to the file headers on PRs #2 and #1 tonight.
- Blockers: Finals this week. After the transfer to msu-denver, Soul only has Write access, which can't invite people or turn on branch protection. Will message the professor for admin access, or the team may make a new repo.

Pete Dives (Role C)

- Done: Checked the repo after the transfer. Found that Soul lost admin access and that the "main" ruleset is disabled and doesn't require an approving review. Offered a Sprint 1 planning draft to Ethan.
- Next: Review and approve PR #2 (US1) once the header fixes are in, then build US3/US4 on top of it.
- Blockers: Waiting on the US1 header fixes.

Decisions:

- Teacher accounts are created with an access code at sign-up (implemented in PR #2). This answers the open question from 12/01.

# 12/04/26-17:39

Participants: Soul Martin, Pete Dives

Soul Martin (Role B)

- Done: Messaged the professor about admin access to the msu-denver repo. No response yet.
- Next: Create a new repo and add everyone.
- Blockers: No admin access on the msu-denver repo.

Pete Dives (Role C)

- Done: Agreed the team should move to a new repo since the professor hasn't responded.
- Next: Review US1/US2 once they're in the new repo.
- Blockers: None.

Decisions:

- Move to a new repository owned by Soul (xsoul279/Project3TeamLeftout-New) so the team has admin access for invites and branch protection.

# 12/05/26-20:06

Participants: Soul Martin, Pete Dives, Caine Mayhew, Ethan Sroka

Soul Martin (Role B)

- Done: Created the new repo, added everyone, and recreated the issues and board. Pushed the header fixes for US1/US2. Merged PRs #1 (US2), #2 (US1), #3 (README draft), and #4 (manual test setup).
- Next: Use case diagram (#14). Invite the professor as a collaborator.
- Blockers: None.

Pete Dives (Role C)

- Done: Opened PR #24, then replaced it with PR #25 (US3 create posts, US4 browse posts, US3 sequence diagram #15, white-box test #17), because #24 was based on the US2 branch and never reached dev. All 56 tests pass in Docker, and the US3/US4 files have 100% coverage. Approved PRs #2 through #5. Reviewed the class diagram (#5). Checked the repo against the rubric and posted task owners for the remaining work. Closed issues #6, #7, #15, and #17 after #25 merged.
- Next: Selenium black-box test (#18), written against posts so it doesn't depend on US5.
- Blockers: None.

Caine Mayhew (Role D)

- Done: Updated the class diagram (#5) based on review feedback. Branched US5 off dev. Reviewed, approved, and merged PR #25.
- Next: Move US5 onto the merged dev branch and finish US5 and US6 before 2 PM tomorrow.
- Blockers: Behind on the Selenium test, so Pete took it over. Works 3 PM to 11 PM tomorrow.

Ethan Sroka (Role A)

- Done: Got access to the new repo and moved the local repo over to it. Updated issue and PR numbers in the scrum notes. Claimed scrum notes for sprints 1 and 2.
- Next: Open the scrum notes PR into dev tonight. Write the sprint 1 review and retrospective and the sprint 2 notes. Approve the first dev to main release tomorrow. Fill out the evaluation form.
- Blockers: None.

Decisions:

- Only main needs branch protection with 1 approving review (per the assignment). dev was left unprotected so PRs don't get stuck before the deadline, but the team still reviews before merging.
- First release (dev to main, #21) planned for tomorrow around noon, after #25 and #5 merge.
