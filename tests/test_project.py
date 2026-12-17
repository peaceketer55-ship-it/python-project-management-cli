
from models.project import Project


def test_create_project():
    project = Project(1, "Website", "Build a website", 10)
    assert project.project_id == 1
    assert project.name == "Website"
    assert project.description == "Build a website"
    assert project.user_id == 10
    assert project.tasks == []


def test_add_task():
    project = Project(1, "Website", "Build a website", 10)
    project.add_task("Homepage")
    assert "Homepage" in project.tasks


def test_remove_task():
    project = Project(1, "Website", "Build a website", 10)
    project.add_task("Homepage")
    project.remove_task("Homepage")
    assert "Homepage" not in project.tasks


def test_list_tasks():
    project = Project(1, "Website", "Build a website", 10)
    project.add_task("Homepage")
    project.add_task("Navbar")
    assert len(project.list_tasks()) == 2
