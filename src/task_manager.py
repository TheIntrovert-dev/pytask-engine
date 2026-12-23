
"""Business logic for creating and managing tasks."""

from src.storage import JSONStorage
from src.task import Task


class TaskManager:
    """Manage tasks and persist changes."""

    def __init__(self, storage: JSONStorage | None = None):
        self.storage = storage or JSONStorage()
        self.tasks = self.storage.load_tasks()

    def generate_task_id(self) -> str:
        """Generate the next sequential task ID."""
        numbers = []

        for task in self.tasks:
            if task.id.startswith("TSK-"):
                try:
                    numbers.append(int(task.id[4:]))
                except ValueError:
                    continue

        next_number = max(numbers, default=0) + 1
        return f"TSK-{next_number:03d}"

    def add_task(self, title: str, description: str) -> Task:
        task_id = self.generate_task_id()

        task = Task(
            title=title,
            description=description,
            task_id=task_id
        )

        self.tasks.append(task)
        self.storage.save_tasks(self.tasks)
        return task

    def list_tasks(self) -> list[Task]:
        return list(self.tasks)

    def get_task(self, task_id: str) -> Task | None:
        wanted_id = task_id.strip()

        for task in self.tasks:
            if task.id == wanted_id:
                return task

        return None

    def complete_task(self, task_id: str) -> Task | None:
        task = self.get_task(task_id)

        if task is None:
            return None

        task.mark_completed()
        self.storage.save_tasks(self.tasks)
        return task

    def delete_task(self, task_id: str) -> bool:
        task = self.get_task(task_id)

        if task is None:
            return False

        self.tasks.remove(task)
        self.storage.save_tasks(self.tasks)
        return True
