Date/Time: 12/05/26

Participants: Soul Martin, Pete Dives, Caine Mayhew, Jose Torres, Ethan Sroka (held asynchronously in Discord)

What went well:

- We agreed on the setup early (Flask, Docker Compose, Postgres, folder layout, User model), so US3/US4 could get started while US1/US2 were still being finished.
- The post rules for US3 were shared in Discord before anyone started coding, which should make US7 and US8 easier since they use the same rules.
- PRs got tested before they were merged, and feedback from reviews got addressed pretty quickly.
- Everyone was willing to jump in and help when someone got busy, like Pete picking up the Selenium test so Caine could focus on US5/US6.

What could improve:

- Moving the repo to msu-denver took away Soul's admin access, so we couldn't add people or protect main. We lost about two days waiting before we decided to just make a new repo.
- Stacking PRs on top of each other got a little confusing. PR #24 ended up merging into the US2 branch instead of dev, so it had to be reopened as #25. Fixing headers on two branches separately also caused some merge conflicts.
- Most of the documentation (scrum notes, diagrams, README, burndown) got pushed to the end, so there's a lot to finish on the last day.
- The board didn't always get updated as work moved along, and a couple of finished stories (US1, US2) never got closed.

Proposed improvements:

- Start documentation while we write the code instead of backtracking at the end of coding.
- Log daily scrums in Discord and make sure to write them up day by day instead of catching up (this is harder to do with busy schedules, but would be more helpful).
- Make sure we add the instructor as a collaborator right away when creating a repo, and confirm who has admin access before moving or transferring.
- When one PR is built on top of another, double check that it's pointed at dev before merging.
- Add "Closes #N" to PR descriptions and move cards on the board as we go, so it stays up to date.
