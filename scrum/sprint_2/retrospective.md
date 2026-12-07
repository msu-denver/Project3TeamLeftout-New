Date/Time: 12/06/26

Participants: Soul Martin, Pete Dives, Caine Mayhew, Jose Torres, Ethan Sroka (held asynchronously in Discord)

What went well:

- Everyone pitched in on the last day and a lot got done in a short amount of time.
- Reviews caught real bugs before they got merged. Pete ran branches before approving them so we found things like a stray character that crashed every post page.
- We covered for each other when someone was busy. Pete pushed the US6 typo fixes while Caine was at work and Soul offered to help anyone on Sunday.
- The project board got updated as work moved along this sprint, so it was easier to see where things stood.

What could improve:

- A lot of work landed on the last day so there wasn't much room for mistakes.
- A few PRs were opened before the app was run locally, so small typos made it in and broke the app until they got fixed.
- Some PRs pointed at main instead of dev, and the class diagram and coverage PRs both changed the README which caused a conflict.
- When dev got merged into the US6 branch the conflict fix dropped the teacher answer message. The test for it only runs on Postgres so it didn't get caught until Pete ran the full suite (fixed in PR #38).
- Not everyone posted daily updates in Discord so it was harder to track where some work was at (we could still see it on GitHub).

Proposed improvements:

- Run the app and the tests locally before opening a PR so we catch typos before someone else has to.
- Double check that every PR is pointed at dev before asking for a review.
- After fixing a merge conflict run the full test suite (including Postgres) again so nothing gets lost in the merge.
- Have one person own the README and have everyone else send them their sections, so we don't keep running into conflicts.
- Post a short daily update in Discord even if it's just one line, so the scrum notes and the board stay accurate.
- Plan to have the code done a day or two before the deadline, so the last day can go to testing, docs and releases.
