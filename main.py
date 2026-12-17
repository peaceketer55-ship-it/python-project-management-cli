
import argparse

from rich.console import Console
from rich.table import Table

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data

console = Console()


def next_id(items, key):
    """Generate the next available ID."""
    return max([item[key] for item in items], default=0) + 1


def create_parser():
    """Create all CLI commands and their arguments."""

    parser = argparse.ArgumentParser(
        description="Python Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(dest="command")

    # Add user
    p = subparsers.add_parser("add-user", help="Create a user")
    p.add_argument("--name", required=True)
    p.add_argument("--email", required=True)

    # List users
    subparsers.add_parser("list-users", help="List all users")

    # Add project
    p = subparsers.add_parser("add-project", help="Create a project")
    p.add_argument("--name", required=True)
    p.add_argument("--description", required=True)
    p.add_argument("--user-id", type=int, required=True)

    # List projects
    p = subparsers.add_parser("list-projects", help="List projects")
    p.add_argument("--user-id", type=int)

    # Search projects
    p = subparsers.add_parser("search-projects", help="Search user projects")
    p.add_argument("--user-id", type=int, required=True)

    # Add task
    p = subparsers.add_parser("add-task", help="Create a task")
    p.add_argument("--title", required=True)
    p.add_argument("--description", required=True)
    p.add_argument("--project-id", type=int, required=True)

    # List tasks
    p = subparsers.add_parser("list-tasks", help="List project tasks")
    p.add_argument("--project-id", type=int)

    # Complete task
    p = subparsers.add_parser("complete-task", help="Complete a task")
    p.add_argument("--task-id", type=int, required=True)

    # Add contributor
    p = subparsers.add_parser(
        "add-contributor", help="Assign a user to a task"
    )
    p.add_argument("--task-id", type=int, required=True)
    p.add_argument("--user-id", type=int, required=True)

    return parser


def add_user(args):
    """Create and save a new user."""

    data = load_data()

    if any(user["email"].lower() == args.email.lower()
           for user in data["users"]):
        raise ValueError("A user with this email already exists.")

    user_id = next_id(data["users"], "user_id")
    user = User(user_id, args.name, args.email)

    data["users"].append({
        "user_id": user.user_id,
        "name": user.name,
        "email": user.email,
        "projects": []
    })

    save_data(data)
    console.print(f"[green]User '{user.name}' created successfully![/green]")


def list_users(args):
    """Display all registered users."""

    data = load_data()

    table = Table(title="Registered Users")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Email")

    for user in data["users"]:
        table.add_row(
            str(user["user_id"]),
            user["name"],
            user["email"]
        )

    console.print(table)


def add_project(args):
    """Create a project and assign it to a user."""

    data = load_data()

    user = next(
        (u for u in data["users"] if u["user_id"] == args.user_id),
        None
    )

    if user is None:
        raise ValueError("User not found.")

    project_id = next_id(data["projects"], "project_id")

    project = Project(
        project_id,
        args.name,
        args.description,
        args.user_id
    )

    data["projects"].append({
        "project_id": project.project_id,
        "name": project.name,
        "description": project.description,
        "user_id": project.user_id,
        "tasks": []
    })

    user["projects"].append(project_id)

    save_data(data)
    console.print(
        f"[green]Project '{project.name}' created successfully![/green]"
    )


def list_projects(args):
    """Display all projects or projects belonging to one user."""

    data = load_data()

    table = Table(title="Projects")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Description")
    table.add_column("User ID")

    projects = data["projects"]

    if args.user_id is not None:
        projects = [
            p for p in projects if p["user_id"] == args.user_id
        ]

    for project in projects:
        table.add_row(
            str(project["project_id"]),
            project["name"],
            project["description"],
            str(project["user_id"])
        )

    console.print(table)


def search_projects(args):
    """Search for projects assigned to a particular user."""

    data = load_data()

    user = next(
        (u for u in data["users"] if u["user_id"] == args.user_id),
        None
    )

    if user is None:
        raise ValueError("User not found.")

    projects = [
        p for p in data["projects"]
        if p["user_id"] == args.user_id
    ]

    console.print(f"Projects belonging to {user['name']}:")

    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    for project in projects:
        console.print(
            f"{project['project_id']}: {project['name']}"
        )


def add_task(args):
    """Create a task and assign it to a project."""

    data = load_data()

    project = next(
        (p for p in data["projects"]
         if p["project_id"] == args.project_id),
        None
    )

    if project is None:
        raise ValueError("Project not found.")

    task_id = next_id(data["tasks"], "task_id")

    task = Task(
        task_id,
        args.title,
        args.description,
        args.project_id
    )

    task_data = {
        "task_id": task.task_id,
        "title": task.title,
        "description": task.description,
        "project_id": task.project_id,
        "completed": task.completed,
        "contributors": []
    }

    data["tasks"].append(task_data)
    project["tasks"].append(task_id)

    save_data(data)
    console.print(
        f"[green]Task '{task.title}' created successfully![/green]"
    )


def list_tasks(args):
    """Display all tasks or tasks belonging to one project."""

    data = load_data()

    tasks = data["tasks"]

    if args.project_id is not None:
        tasks = [
            t for t in tasks if t["project_id"] == args.project_id
        ]

    table = Table(title="Tasks")
    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Project ID")
    table.add_column("Status")
    table.add_column("Contributors")

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        table.add_row(
            str(task["task_id"]),
            task["title"],
            str(task["project_id"]),
            status,
            ", ".join(map(str, task["contributors"]))
        )

    console.print(table)


def complete_task(args):
    """Mark a task as completed."""

    data = load_data()

    task_data = next(
        (t for t in data["tasks"] if t["task_id"] == args.task_id),
        None
    )

    if task_data is None:
        raise ValueError("Task not found.")

    task = Task(
        task_data["task_id"],
        task_data["title"],
        task_data["description"],
        task_data["project_id"]
    )

    task.completed = task_data["completed"]
    task.mark_complete()

    task_data["completed"] = task.completed

    save_data(data)
    console.print("[green]Task marked as completed![/green]")


def add_contributor(args):
    """Assign an existing user to a task."""

    data = load_data()

    task = next(
        (t for t in data["tasks"] if t["task_id"] == args.task_id),
        None
    )

    if task is None:
        raise ValueError("Task not found.")

    user = next(
        (u for u in data["users"] if u["user_id"] == args.user_id),
        None
    )

    if user is None:
        raise ValueError("User not found.")

    if args.user_id not in task["contributors"]:
        task["contributors"].append(args.user_id)
        save_data(data)
        console.print(
            f"[green]{user['name']} added as a contributor![/green]"
        )
    else:
        console.print("[yellow]User is already a contributor.[/yellow]")


def main():
    """Run the project management application."""

    parser = create_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        return

    commands = {
        "add-user": add_user,
        "list-users": list_users,
        "add-project": add_project,
        "list-projects": list_projects,
        "search-projects": search_projects,
        "add-task": add_task,
        "list-tasks": list_tasks,
        "complete-task": complete_task,
        "add-contributor": add_contributor
    }

    try:
        commands[args.command](args)
    except (ValueError, OSError) as error:
        console.print(f"[red]Error: {error}[/red]")


if __name__ == "__main__":
    main()
