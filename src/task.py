
"""Task model and task-specific validation."""

from datetime import datetime, timezone


class Task:
    VALID_STATUSES = {"pending", "completed"}

    def __init__(
        self,
        title: str,
        description: str,
        task_id: str,
        status: str = "pending",
        created_at: str | None = None,
    ):
        title = title.strip()
        description = description.strip()

        if not title:
            raise ValueError("Task title cannot be empty.")

        if not description:
            raise ValueError("Task description cannot be empty.")

        if status not in self.VALID_STATUSES:
            raise ValueError(f"Invalid task status: {status}")

        self.id = task_id
        self.title = title
        self.description = description
        self.status = status
        self.created_at = created_at or datetime.now(
            timezone.utc
        ).isoformat()

    def mark_completed(self):
        self.status = "completed"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            description=data["description"],
            task_id=data["id"],
            status=data["status"],
            created_at=data["created_at"],
        )
