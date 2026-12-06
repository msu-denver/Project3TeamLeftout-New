# Overview

The goal of this assignment is to give you a final opportunity to apply key software engineering practices covered throughout the semester, including project management, teamwork, version control, design, coding best practices, object-oriented principles, and quality assurance. 

# Instructions

You and your team of 3 to 5 members have the freedom to choose what to implement for this project, provided you meet the requirements outlined in this section. 

The first requirement is that the software must be a web application with a Python-based backend that supports user registration and authentication. The project must include at least six user stories. Each user story must include acceptance criteria, an estimated business value, a story point estimate, and a priority score derived from business value and dependencies.

Additionally, you are required to use Scrum as your development methodology, completing at least two sprints during the project. All Scrum ceremonies must be documented using the provided templates and saved in the scrum/ folder. At a minimum, teams must document sprint planning meetings, daily scrums, sprint reviews, and sprint retrospectives.

Each team must create a separate public GitHub repository under the [msu-denver](https://github.com/msu-denver/) organization. Add all team members and the instructor as collaborators to ensure proper access. The project's repository must maintain two long-lived branches:

* **main**: for the stable releases and
* **dev**: for ongoing development. 

To preserve code quality, the **main** branch must be protected and require at least one peer review and approval before pull requests can be merged. This workflow promotes stability, accountability, and best practices in version control.

```
Share the URL of your project's GitHub repository here.
```

The repository should have, at a minimum, the following structure:

```
README.md
Dockerfile
docker-compose.yml (if using a multi-layer architecture)
requirements.txt
src/
tests/
uml/
scrum/
htmlcov/
```

Feel free to add other folders and files as needed. 

Use the provided [README_TEMPLATE.md](README_TEMPLATE.md) as the basis for the repository’s **README.md** file.

The repository README must include a mission statement, a use case diagram, a sequence diagram, and a class diagram representing the project's model classes.

All source code must include a consistent header comment with a brief description and the author(s). It should comply with the PEP 8 style standard and will be reviewed for best practices, including proper commenting, meaningful naming, clean formatting, effective function decomposition, adherence to object-oriented principles, robust error handling, and other quality guidelines.

Provide at least one clearly identified white-box test and one clearly identified black-box test. Describe the purpose of each test, the functionality being tested, and the outcome. Neither test may target user registration or authentication features. Additionally, generate a **test coverage** report under **htmlcov** using Python’s coverage tool to show how much of the code is exercised by your tests.

The final product must be deployed using Docker containerization technology and include all project dependencies frozen in a **requirements.txt** file. Teams seeking the bonus points should implement persistent storage using a database other than SQLite and follow a minimum three-layer architecture (presentation, business logic, and data access). Such projects must be deployed with Docker Compose using at least two containers.

A final progress report must be submitted. The report should include sprint summaries, completed and incomplete user stories, lessons learned, and a burndown chart. An image generated from the burndown chart must be displayed in the repository README.

# Self and Team Evaluation 

Students must complete a self-evaluation and evaluate their team members using [this](TBD) form. This is a mandatory requirement, and the team’s grade will be placed on hold until all members have submitted their evaluations.

# Rubric

✅ Documentation (35 points)

```
+5 Project README: Mission statement
+5 Project README: Use case diagram
+5 Project README: Sequence diagram
+10 Project README: User stories
+5 Project README: Class diagram for model classes
+5 Project README: Test coverage report using Python’s coverage
```

✅ Repository & Process (30 points)

```
+5 GitHub repository organization, branches, and main branch protection
+10 Scrum notes
+15 Team/self evaluation
```

✅ Implementation & Quality (25 points)

```
+10 Implementation of required user stories
+5 Code inspection: PEP8 compliance
+5 Code inspection: Comments, naming, functions, formatting, OOP best practices, error handling
+5 Project deployment
```

✅ Testing (10 points)

```
+10 Testing requirements
```

Total: 100 points

✅ Bonus (5 points)

```
+5 Deployment using Docker Compose and multi-layer architecture
+1 Each optional user story implemented (max 5 points)
```

❌ Penalties

```
-10 User creation not available/working
-10 User authentication not available/working
-5 For each user story not completed (up to 25 points deduction)
-5 Little or no evidence of continuous development on the main branch
-5 Little or no evidence of continuous development on the dev branch
-5 No burndown chart was created
```

## Test coverage

The US1–US4 suite on `dev` (`9ea0e61`) passed all 56 tests and measured **87.82%** combined statement and branch coverage. The run includes the PostgreSQL tests for registration, login, and posts, plus the white-box tests for post validation. [HTML coverage report](htmlcov/index.html)

The committed report refers readers to the original source files for attribution. Regenerating the report includes the full source comments.

From the repository root, use Python 3.12 or 3.13 and Docker to create an isolated test environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt

docker run --detach --rm --name campusboard-coverage-db \
  --env POSTGRES_PASSWORD=coverage-local-only \
  --publish 127.0.0.1::5432 postgres:16
docker exec campusboard-coverage-db pg_isready -h 127.0.0.1 -U postgres
```

Once PostgreSQL reports that it is accepting connections, run the suite and generate the report.

```bash
export TEST_DATABASE_URL="postgresql+psycopg://postgres:coverage-local-only@$(docker port campusboard-coverage-db 5432/tcp)/postgres"
RUN_REGISTRATION_DB_TESTS=1 RUN_AUTH_DB_TESTS=1 RUN_POSTS_DB_TESTS=1 \
  python -m coverage run --branch --source=src/campusboard -m unittest discover -s tests -v
python -m coverage report --precision=2 --show-missing
python -m coverage html --skip-empty -d htmlcov --precision=2 --title "CampusBoard coverage"

docker stop campusboard-coverage-db
unset TEST_DATABASE_URL
```
