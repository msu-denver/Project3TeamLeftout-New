# Project 3 – Team Left Out

## Overview

Our idea is to build a message board where students can talk to each other, discuss assignments, and ask teachers questions.

The website will have two types of accounts: students and teachers. Students can create posts and ask questions, and both students and teachers can join discussions. Teachers can also leave answers that are marked as coming from a teacher.

## Team assignments

We will all work together on the project rather than split into fixed roles. Each person will take the lead on a few tasks, but everyone will help with coding, testing, documentation, and reviewing each other's work.

The Scrum Master will be a floating position, helping wherever needed and keeping track of meetings, progress, and any issues the team runs into.

| Team member | Main user stories | Additional tasks |
|---|---|---|
| Member 1 (Scrum Master) | Float between US1–US8 as needed | Scrum notes, sprint planning, help with charts and testing |
| Member 2 | US1, US2 | Use case diagram, test registration and login |
| Member 3 | US3, US4 | Sequence diagram, white-box testing for post validation |
| Member 4 | US5, US6 | Class diagram, black-box testing for comments and teacher answers |
| Member 5 | US7, US8 (optional); help with US3–US6 first | Sprint board, progress chart and test coverage report |

## User Stories

### US1 – Register an account (Required)
As a user, I want to register an account so that I can access the message board.

**Acceptance criteria**
- Given that I enter valid account information, when I register, then my account is created.
- Given that my email is already registered or my information is incomplete, when I submit the form, then I see an error.
- Given that I register as a teacher, when my account is approved or verified, then I receive teacher permissions. Passwords are stored securely as hashes.

### US2 – Log in and log out (Required)
As a user, I want to log in and out so that I can securely access my account.

**Acceptance criteria**
- Given that I have an account, when I enter the correct login information, then I can access the message board.
- Given that I enter incorrect information, when I try to log in, then I see an error.
- Given that I am logged in, when I log out, then I can no longer access pages that require login.

### US3 – Create posts (Required)
As a student, I want to create posts so that I can ask questions or start discussions.

**Acceptance criteria**
- Given that I am logged in as a student, when I submit a post with a title, message, subject, and post type, then it appears on the board with my name and the time it was posted.
- Given that a required field is missing, when I submit a post, then I see an error and the post is not saved.
- Given that I am not logged in as a student, when I try to create a post, then I am not allowed to do so.

### US4 – Browse posts (Required)
As a user, I want to browse posts so that I can read questions and discussions.

**Acceptance criteria**
- Given that I am logged in, when I open the message board, then I can see posts with their titles, authors, subjects, and post types, newest first.
- Given that I select a post, when I open it, then I can read the full message and any replies.
- Given that there are no posts, when I open the board, then I see a message letting me know.

### US5 – Comment and reply (Required)
As a user, I want to comment and reply to posts so that I can join discussions.

**Acceptance criteria**
- Given that I am logged in and viewing a post, when I submit a comment, then it appears under that post with my name and the time it was posted.
- Given that my comment is empty or the post does not exist, when I submit it, then it is not saved and I receive an error.

### US6 – Answer student questions (Required)
As a teacher, I want to answer student questions so that I can help students understand the material.

**Acceptance criteria**
- Given that I am logged in as a teacher, when I answer a student's question, then my reply is marked as a teacher answer.
- Given that I am logged in as a student, when I try to submit a teacher answer, then the request is denied. I can still leave a regular comment.
- Given that a post is a discussion rather than a question, when I try to submit a teacher answer, then the request is denied.

### US7 – Edit and delete posts (Optional)
As a student, I want to edit or delete my own posts so that I can fix mistakes or remove posts I no longer need.

**Acceptance criteria**
- Given that I created a post, when I edit it and save my changes, then the updated post appears on the board.
- Given that I created a post, when I confirm deletion, then the post and its replies are removed.
- Given that someone else created a post, when I try to edit or delete it, then I am not allowed to do so.

### US8 – Filter posts by subject (Optional)
As a user, I want to filter posts by subject so that I can find discussions that are relevant to me.

**Acceptance criteria**
- Given that posts have different subjects, when I select a subject, then only matching posts appear.
- Given that a filter is active, when I clear it, then all posts appear again.
- Given that no posts match my filter, when I select a subject, then I see a message letting me know.

## Product Backlog

User value: 3 = high, 2 = medium, 1 = low. Our initial priority score is user value divided by story points. We will confirm the scoring method with the assignment and adjust estimates together if needed. The rank follows the order in which we need to complete the stories, with required stories first.

| ID | Rank | User value | Story points | Priority score | Depends on | Type |
|---|---:|---:|---:|---:|---|---|
| US1 | 1 | 3 | 3 | 1.00 | — | Required |
| US2 | 2 | 3 | 3 | 1.00 | US1 | Required |
| US3 | 3 | 3 | 5 | 0.60 | US2 | Required |
| US4 | 4 | 3 | 3 | 1.00 | US2, US3 | Required |
| US5 | 5 | 3 | 5 | 0.60 | US4 | Required |
| US6 | 6 | 3 | 3 | 1.00 | US5 | Required |
| US7 | 7 | 2 | 3 | 0.67 | US3 | Optional |
| US8 | 8 | 2 | 3 | 0.67 | US4 | Optional |
| **Total** | | | **28** | | | |

## Sprint Planning

We will start with Sprint 0 to agree on the idea, divide the work, and review the user stories before coding. We are aiming for two one-week development sprints, with an initial capacity of 14 story points per sprint.

| Sprint | What we will work on | Story points |
|---|---|---:|
| Sprint 0 | Planning and agreeing on assignments | 0 |
| Sprint 1 | US1 → US2 → US3 → US4 | 14 |
| Sprint 2 | US5 → US6, then US7 and US8 if time allows | 14 |

Our six required stories total 22 points. The optional stories add another 6 points. We will focus on getting the required features working before starting the optional ones.

## Development Process

We will use Scrum to keep track of our work, discuss problems, and help each other throughout the project. Everyone will participate in sprint planning, daily check-ins, sprint reviews, and retrospectives. We will keep meeting notes in the `scrum/` folder and use our shared task board to track work. We will review each other's changes before merging.

## Testing

Everyone will test the features they work on and help check each other's work. We will also complete the following tests for the assignment:

| Test | What we will check | Lead | Result |
|---|---|---|---|
| White-box test | Check the different paths in the post validation code, including valid and incomplete posts (US3). | Member 3 | Not tested yet |
| Black-box test | Submit a comment through the application and check that it appears under the correct post (US5). | Member 4 | Not tested yet |

We will also check login, registration, teacher permissions, and any optional features we complete. We will add actual test results as we work on the project.
