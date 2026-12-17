Project Tracker CLI

A command-line project and task manager built in Python. It uses object-oriented models to link users, projects, and tasks, formats terminal output with rich, and persists data locally in JSON.

Features

• User Management: Add team members with email validation (Person → User inheritance) and view the roster.
• Project Tracking: Create projects with due dates under specific users and filter project lists by owner.
• Task Assignment: Break projects into tasks, assign one or more contributors, and mark tasks as completed.
• Local Persistence: Automatically saves and reloads state from data/db.json, recovering cleanly if the file is missing or corrupted.

Setup Instructions

Make sure you have Python 3.10+ and pipenv installed:
bash
git clone <your-github-repo-url>
cd cli-project
pip install pipenv
pipenv install --dev
Use code with caution.

Running CLI Commands

Run commands with pipenv run python main.py <command> (or activate the shell first via pipenv shell).
Users
bash
pipenv run python main.py add-user --name "Alex" --email "alex@example.com"
pipenv run python main.py list-users
Use code with caution.
Projects
bash
pipenv run python main.py add-project --user "Alex" --title "CLI Tool" --desc "Build project tracker" --due "2026-12-31"
pipenv run python main.py list-projects
pipenv run python main.py list-projects --user "Alex"
Use code with caution.
Tasks
bash
pipenv run python main.py add-task --project "CLI Tool" --title "Implement add-task" --contributors "Alex" "Sam"
pipenv run python main.py list-tasks --project "CLI Tool"
pipenv run python main.py complete-task --id 1
Use code with caution.
Run pipenv run python main.py --help anytime to see all available commands and flags, or run pipenv run pytest to execute the test suite.

Known Issues

• Unique Project Titles: Tasks look up their parent project by title, so project names must be unique across the workspace.
• Single-User Local Storage: Data is stored in a local JSON file (data/db.json), so concurrent writes from multiple terminals are not supported.