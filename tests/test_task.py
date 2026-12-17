
from models.task import Task


def test_create_task():
    task = Task(1, "Homepage", "Build homepage", 10)
    assert task.task_id == 1
    assert task.title == "Homepage"
    assert task.description == "Build homepage"
    assert task.project_id == 10
    assert task.completed is False
    assert task.contributors == []


def test_mark_complete():
    task = Task(1, "Homepage", "Build homepage", 10)
    task.mark_complete()
    assert task.completed is True


def test_mark_pending():
    task = Task(1, "Homepage", "Build homepage", 10)
    task.mark_complete()
    task.mark_pending()
    assert task.completed is False


def test_add_contributor():
    task = Task(1, "Homepage", "Build homepage", 10)
    task.add_contributor(1)
    task.add_contributor(2)
    assert task.contributors == [1, 2]


def test_prevent_duplicate_contributors():
    task = Task(1, "Homepage", "Build homepage", 10)
    task.add_contributor(1)
    task.add_contributor(1)
    assert task.contributors == [1]


def test_remove_contributor():
    task = Task(1, "Homepage", "Build homepage", 10)
    task.add_contributor(1)
    task.remove_contributor(1)
    assert task.contributors == []


def test_task_string():
    task = Task(1, "Homepage", "Build homepage", 10)
    assert str(task) == "1 - Homepage [Pending]"
    task.mark_complete()
    assert str(task) == "1 - Homepage [Completed]"
