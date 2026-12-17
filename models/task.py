
class Task:
    """Represent a task within a project."""

    def __init__(self, task_id, title, description, project_id):
        """Initialize a new task."""
        self.task_id = task_id
        self.title = title
        self.description = description
        self.project_id = project_id
        self.completed = False
        self.contributors = []

    def mark_complete(self):
        """Mark the task as completed."""
        self.completed = True

    def mark_pending(self):
        """Mark the task as pending."""
        self.completed = False

    def add_contributor(self, user_id):
        """Add a contributor without duplicates."""
        if user_id not in self.contributors:
            self.contributors.append(user_id)

    def remove_contributor(self, user_id):
        """Remove a contributor."""
        if user_id in self.contributors:
            self.contributors.remove(user_id)

    def __str__(self):
        """Return the task and its status."""
        status = "Completed" if self.completed else "Pending"
        return f"{self.task_id} - {self.title} [{status}]"
