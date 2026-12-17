
class User:
    """Represent a user in the project management system."""

    def __init__(self, user_id, name, email):
        """Initialize a new user."""
        self.user_id = user_id
        self.name = name
        self.email = email
        self.projects = []

    def add_project(self, project):
        """Add a project to the user."""
        if project not in self.projects:
            self.projects.append(project)

    def remove_project(self, project):
        """Remove a project from the user."""
        if project in self.projects:
            self.projects.remove(project)

    def list_projects(self):
        """Return the user's projects."""
        return self.projects

    def __str__(self):
        """Return a readable user description."""
        return f"{self.user_id} - {self.name} ({self.email})"
