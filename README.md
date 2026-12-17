
# Python Project Management CLI Tool

## Description

A Python command-line application for managing users, projects, and tasks. It uses Object-Oriented Programming (OOP), JSON file storage, and command-line arguments.

## Features

- Create and list users.
- Create and list projects.
- Assign projects to users.
- Search projects by user ID.
- Create and list tasks.
- Assign multiple contributors to tasks.
- Mark tasks as completed.
- Save and load application data using JSON.
- Display formatted CLI tables using Rich.

## Technologies Used

- Python 3.10+
- Object-Oriented Programming
- argparse
- JSON
- Rich
- pytest
- Pipenv
- Git and GitHub

## Project Structure

```text
project-management-cli/
├── data/
│   └── database.json
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── project.py
│   └── task.py
├── utils/
│   ├── __init__.py
│   └── storage.py
├── tests/
│   ├── test_user.py
│   ├── test_project.py
│   ├── test_task.py
│   └── test_storage.py
├── main.py
├── Pipfile
├── Pipfile.lock
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/peaceketer55-ship-it/python-project-management-cli.git
cd python-project-management-cli
```

Install dependencies:

```bash
pipenv install
pipenv install --dev pytest
```

## Running the Application

Display available commands:

```bash
PYTHONPATH=. pipenv run python main.py --help
```

### User Management

Create a user:

```bash
PYTHONPATH=. pipenv run python main.py add-user --name Peace --email peace@example.com
```

List users:

```bash
PYTHONPATH=. pipenv run python main.py list-users
```

### Project Management

Create a project:

```bash
PYTHONPATH=. pipenv run python main.py add-project --name "School Management System" --description "A system for managing school activities" --user-id 1
```

List projects:

```bash
PYTHONPATH=. pipenv run python main.py list-projects
```

Search projects:

```bash
PYTHONPATH=. pipenv run python main.py search-projects --user-id 1
```

### Task Management

Create a task:

```bash
PYTHONPATH=. pipenv run python main.py add-task --title "Design Login Page" --description "Create the login page" --project-id 1
```

List tasks:

```bash
PYTHONPATH=. pipenv run python main.py list-tasks
```

Complete a task:

```bash
PYTHONPATH=. pipenv run python main.py complete-task --task-id 1
```

Add a contributor:

```bash
PYTHONPATH=. pipenv run python main.py add-contributor --task-id 1 --user-id 1
```

## Running Tests

```bash
PYTHONPATH=. pipenv run pytest -v
```

The project currently has 20 passing automated tests.

## Data Persistence

Application data is stored locally in `data/database.json`.

The application uses JSON to save and retrieve users, projects, and tasks between executions.

## Future Improvements

- Add user authentication.
- Add project and task deletion.
- Add task priorities and due dates.
- Integrate a relational database.
- Add a graphical user interface.

## Author

**Peace Keter**

Software Engineering Student  
Moringa School
