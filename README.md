# Multi-User Project Management CLI Tool

A Python-based Command-Line Interface (CLI) application for managing users, projects, and tasks. Built with Object-Oriented Programming (OOP) principles, `argparse`, `rich` terminal formatting, and local JSON persistence.

## Features

- **User Management:** Create and list developers/users with email validation and inheritance (`Person` → `User`).
- **Project Management:** Assign projects with due dates to specific users (One-to-Many relationship) and filter projects by owner.
- **Task Tracking:** Add tasks to projects, assign multiple contributors (Many-to-Many support), and mark tasks as completed.
- **Persistent Storage:** Automatically saves and reloads all users, projects, and tasks via `data/db.json` with built-in error handling for missing or corrupted files.
- **Styled CLI Output:** Renders clean, readable tables and status indicators using the `rich` library.

## Project Structure

```text
cli-project/
├── data/
│   └── db.json             # Local JSON database for persistence
├── models/
│   ├── __init__.py
│   ├── person.py           # Base Person class with property validation
│   ├── user.py             # User class inheriting from Person
│   ├── project.py          # Project class linked to Users and Tasks
│   └── task.py             # Task class with status and contributor tracking
├── tests/
│   ├── __init__.py
│   ├── test_cli.py         # Unit tests for CLI subcommands
│   └── test_models.py      # Unit tests for OOP models and relationships
├── utils/
│   ├── __init__.py
│   ├── storage.py          # JSON serialization, deserialization, and error handling
│   └── validators.py       # Date parsing and validation via python-dateutil
├── main.py                 # CLI entry point using argparse
├── Pipfile                 # Project dependencies managed by Pipenv
├── Pipfile.lock
└── README.md
```

## Prerequisites & Setup

1. **Clone the repository:**
   ```bash
   git clone <your-github-repo-url>
   cd cli-project
   ```

2. **Install dependencies using Pipenv** (requires Python 3.10+):
   ```bash
   pip install pipenv
   pipenv install --dev
   ```

## Usage & CLI Commands

Run commands through `pipenv run python main.py <command>` (or activate the virtual environment first with `pipenv shell`).

### 1. User Commands
- **Add a new user:**
  ```bash
  pipenv run python main.py add-user --name "Alex" --email "alex@example.com"
  ```
- **List all users:**
  ```bash
  pipenv run python main.py list-users
  ```

### 2. Project Commands
- **Add a project to a user:**
  ```bash
  pipenv run python main.py add-project --user "Alex" --title "CLI Tool" --description "Build project tracker" --due-date "2026-12-31"
  ```
- **List all projects:**
  ```bash
  pipenv run python main.py list-projects
  ```
- **Filter projects by a specific user:**
  ```bash
  pipenv run python main.py list-projects --user "Alex"
  ```

### 3. Task Commands
- **Add a task to a project (with optional contributors):**
  ```bash
  pipenv run python main.py add-task --project "CLI Tool" --title "Implement add-task" --assign "Alex"
  ```
- **List tasks for a project:**
  ```bash
  pipenv run python main.py list-tasks --project "CLI Tool"
  ```
- **Mark a task as completed (by Task ID):**
  ```bash
  pipenv run python main.py complete-task --id 1
  ```

### Help Menu
View all available commands and flags at any time:
```bash
pipenv run python main.py --help
```

## Running Tests

Execute the `pytest` test suite to verify model logic, validation, and CLI command parsing:
```bash
pipenv run pytest
```

## Known Issues & Limitations

- **Duplicate Titles:** Project titles must be unique across the system so tasks can reliably look up their parent project by title.
- **Single-Machine Storage:** Data is stored locally in `data/db.json` and is not synchronized across concurrent users.
