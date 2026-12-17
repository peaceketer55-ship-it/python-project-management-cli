
import json
import os


DEFAULT_DATA = {
    "users": [],
    "projects": [],
    "tasks": []
}


def load_data(file_path="data/database.json"):
    """Load data from the JSON database."""

    if not os.path.exists(file_path):
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Database must contain a JSON object.")

        for key in DEFAULT_DATA:
            if key not in data:
                data[key] = []

            if not isinstance(data[key], list):
                raise ValueError(
                    f"Database field '{key}' must be a list."
                )

        return data

    except json.JSONDecodeError as error:
        raise ValueError("Database contains invalid JSON.") from error


def save_data(data, file_path="data/database.json"):
    """Save application data to the JSON database."""

    if not isinstance(data, dict):
        raise ValueError("Data must be a dictionary.")

    for key in DEFAULT_DATA:
        if key not in data or not isinstance(data[key], list):
            raise ValueError(
                f"Data must contain a list for '{key}'."
            )

    directory = os.path.dirname(file_path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
