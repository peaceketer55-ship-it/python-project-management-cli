
from models.user import User


def test_create_user():
    user = User(1, "Peace", "peace@example.com")
    assert user.user_id == 1
    assert user.name == "Peace"
    assert user.email == "peace@example.com"
    assert user.projects == []


def test_user_string():
    user = User(1, "Peace", "peace@example.com")
    assert str(user) == "1 - Peace (peace@example.com)"


def test_add_project():
    user = User(1, "Peace", "peace@example.com")
    user.add_project("Website")
    assert "Website" in user.projects


def test_remove_project():
    user = User(1, "Peace", "peace@example.com")
    user.add_project("Website")
    user.remove_project("Website")
    assert "Website" not in user.projects
