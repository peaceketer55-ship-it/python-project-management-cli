
# Python Project Management CLI Tool

## Description

The Python Project Management CLI Tool is a command-line application built with Python. It helps users manage projects and tasks efficiently.

The application uses Object-Oriented Programming (OOP), JSON file storage, and command-line arguments.

## Features

- Create and register users.
- Display all registered users.
- Create projects and assign them to users.
- Display all projects.
- Search projects by user ID.
- Create tasks within projects.
- Display tasks.
- Assign multiple contributors to tasks.
- Mark tasks as completed.
- Store application data in a JSON file.
- Load saved data when the application runs.

## Technologies Used

- Python 3.10+
- Object-Oriented Programming (OOP)
- argparse
- JSON
- Rich
- pytest
- Pipenv
- Git and GitHub

## Project Structure

```text
project-management-cli/
│
├── data/
│   └── database.json
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── utils/
│   ├── __init__.py
│   └── storage.py
│
├── tests/
│   ├── test_user.py
│   ├── test_project.py
│   ├── test_task.py
│   └── test_storage.py
│
├── main.py
├── Pipfile
├── Pipfile.lock
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate into the project directory

```bash
cd project-management-cli
```

### 3. Install dependencies

```bash
pipenv install
pipenv install --dev pytest
```

## Running the Application

All commands should be executed from the project root directory.

### Display available commands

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

Search projects by user:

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

Mark a task as completed:

```bash
PYTHONPATH=. pipenv run python main.py complete-task --task-id 1
```

### Task Contributors

Add a contributor to a task:

```bash
PYTHONPATH=. pipenv run python main.py add-contributor --task-id 1 --user-id 1
```

Add another contributor:

```bash
PYTHONPATH=. pipenv run python main.py add-contributor --task-id 1 --user-id 2
```

## Running Tests

Run all automated tests:

```bash
PYTHONPATH=. pipenv run pytest -v
```

The project currently has 20 passing tests.

## Data Persistence

Application data is stored in:

```text
data/database.json
```

The application uses JSON to save and retrieve users, projects, and tasks.

This allows application data to remain available between program executions.

## Error Handling

The application handles common errors, including:

- Invalid user IDs.
- Invalid project IDs.
- Invalid task IDs.
- Invalid JSON data.
- File storage errors.
- Duplicate user emails.

## Future Improvements

- Add user authentication.
- Add project deletion.
- Add task deletion.
- Add task due dates and priorities.
- Add a graphical user interface.
- Integrate a relational database.

## Author

**Peace Keter**

Software Engineering Student  
Moringa School
