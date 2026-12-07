Date/Time: 12/06/26

Participants: Soul Martin, Pete Dives, Caine Mayhew, Jose Torres, Ethan Sroka (held asynchronously in Discord and on GitHub)

Sprint goal: Get comments and replies working and let teachers answer student questions (US5 and US6, 8 points). If we had time we also wanted to add editing/deleting posts and filtering by subject (US7 and US8, 6 bonus points). On top of that we wanted to finish the testing and documentation and do two releases from dev to main.

Result: We hit the goal and got both bonus stories done too! All 14 sprint 2 points are done, which means all 8 stories (28 of 28 points) are finished for the project.

What we finished:

- US5: Comment and Reply (#10, 5 pts), merged in PR #31. Users can comment on a post and reply to comments.
- US6: Answer Student Questions (#11, 3 pts), merged in PR #34. Teachers can answer questions that students post.
- US7: Edit and Delete Posts (#12, 3 pts, bonus), merged in PR #32. Users can edit and delete their own posts.
- US8: Filter Posts by Subject (#13, 3 pts, bonus), merged in PR #29. Users can filter the board by subject.
- The Selenium black-box test (#18) got merged in PR #30. It creates a post and checks that it shows up on the board.
- The test coverage report (#20) got merged in PR #28.
- The class diagram (#16) got merged in PR #5 and the use case diagram (#14) got merged in PR #35.
- The final README (PR #36) got merged with the mission statement, user stories, diagrams and the project board link.
- The sprint 1 and sprint 2 scrum notes got merged in PRs #27 and #33.
- The Sprint 1 release (#21) went out as v1 in PR #37.

Demo and testing:

- Pete ran the US5 and US6 branches before approving them and caught a few bugs before they made it into dev. One stray character made every post page crash and a few typos in US6 kept the app from starting. All of them got fixed before merging.
- Pete also ran the full Postgres test suite on dev and found one failing US6 test. A merge conflict had dropped the "Teacher answer has been added" message. It got fixed in PR #38.
- Final test results: all 106 automated tests pass on dev (including the Postgres and Selenium tests) and coverage is at 90.20% (up from 88.33%).
- Pete ran all 8 stories in the browser on a fresh clone using only the README's setup steps, and all 35 manual checks passed (#19, PR #39).

Burndown:

- The burndown chart (#23, PR #26) shows 14 points left at the end of sprint 1 and 0 left on Dec 6, which matches what we planned.

Merging tonight before the v2 release:

- Burndown chart (PR #26) and final test results (PR #39).
- Sprint 2 release (#22), merging dev into main as v2.
