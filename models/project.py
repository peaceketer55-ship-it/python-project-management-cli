
class Project:
    """Represent a project."""

    def __init__(self, project_id, name, description, user_id):
        """Initialize a new project."""
        self.project_id = project_id
        self.name = name
        self.description = description
        self.user_id = user_id
        self.tasks = []

    def add_task(self, task):
        """Add a task to the project."""
        if task not in self.tasks:
            self.tasks.append(task)

    def remove_task(self, task):
        """Remove a task from the project."""
        if task in self.tasks:
            self.tasks.remove(task)

    def list_tasks(self):
        """Return the project's tasks."""
        return self.tasks

    def __str__(self):
        """Return a readable project description."""
        return f"{self.project_id} - {self.name}: {self.description}"
