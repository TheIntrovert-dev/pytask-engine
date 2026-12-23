
"""JSON persistence for PyTask Engine."""

import json
from pathlib import Path

from src.task import Task


class JSONStorage:
    """Save and load tasks from a JSON file."""

    def __init__(self, file_path="data/tasks.json"):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self.file_path.exists():
            self.save_tasks([])

    def save_tasks(self, tasks):
        try:
            task_data = [task.to_dict() for task in tasks]

            with self.file_path.open("w", encoding="utf-8") as file:
                json.dump(task_data, file, indent=4)

        except OSError as error:
            raise RuntimeError(
                f"Could not save tasks: {error}"
            ) from error

    def load_tasks(self):
        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("Expected a JSON list.")

            return [Task.from_dict(item) for item in data]

        except FileNotFoundError:
            self.save_tasks([])
            return []

        except json.JSONDecodeError as error:
            raise ValueError(
                "The tasks.json file contains invalid JSON."
            ) from error
