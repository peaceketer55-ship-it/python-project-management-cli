
import json
import pytest

from utils.storage import load_data, save_data, DEFAULT_DATA


def test_load_missing_file(tmp_path):
    file_path = tmp_path / "database.json"
    assert load_data(str(file_path)) == DEFAULT_DATA


def test_save_data(tmp_path):
    file_path = tmp_path / "database.json"

    data = {
        "users": [{"user_id": 1, "name": "Peace"}],
        "projects": [],
        "tasks": []
    }

    save_data(data, str(file_path))

    assert file_path.exists()

    with open(file_path, encoding="utf-8") as file:
        assert json.load(file) == data


def test_load_saved_data(tmp_path):
    file_path = tmp_path / "database.json"

    data = {
        "users": [{"user_id": 1, "name": "Peace"}],
        "projects": [{"project_id": 1, "name": "Website"}],
        "tasks": []
    }

    save_data(data, str(file_path))
    assert load_data(str(file_path)) == data


def test_invalid_json(tmp_path):
    file_path = tmp_path / "database.json"
    file_path.write_text("{invalid json", encoding="utf-8")

    with pytest.raises(ValueError):
        load_data(str(file_path))


def test_invalid_data():
    with pytest.raises(ValueError):
        save_data({"users": [], "projects": []})
