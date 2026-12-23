"""Unit tests for PyTask Engine."""

import tempfile
import unittest
from pathlib import Path

from src.storage import JSONStorage
from src.task import Task
from src.task_manager import TaskManager


class TaskModelTests(unittest.TestCase):
    def test_task_gets_unique_id_and_pending_status(self):
        first = Task("First task", "Description one")
        second = Task("Second task", "Description two")

        self.assertNotEqual(first.id, second.id)
        self.assertEqual(first.status, "pending")

    def test_empty_title_is_rejected(self):
        with self.assertRaises(ValueError):
            Task("   ", "A description")

    def test_mark_completed(self):
        task = Task("Test", "Test description")
        task.mark_completed()
        self.assertEqual(task.status, "completed")

    def test_dictionary_round_trip(self):
        original = Task("Test", "Description")
        restored = Task.from_dict(original.to_dict())
        self.assertEqual(restored.to_dict(), original.to_dict())


class TaskManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        file_path = Path(self.temp_dir.name) / "tasks.json"
        self.manager = TaskManager(JSONStorage(str(file_path)))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_find_task(self):
        task = self.manager.add_task("Build API", "Create an API")
        found = self.manager.get_task(task.id)
        self.assertIsNotNone(found)
        self.assertEqual(found.title, "Build API")

    def test_complete_task(self):
        task = self.manager.add_task("Build API", "Create an API")
        completed = self.manager.complete_task(task.id)
        self.assertEqual(completed.status, "completed")

    def test_delete_task(self):
        task = self.manager.add_task("Build API", "Create an API")
        self.assertTrue(self.manager.delete_task(task.id))
        self.assertIsNone(self.manager.get_task(task.id))

    def test_tasks_persist_after_reloading(self):
        task = self.manager.add_task("Persist me", "Save this task")
        reloaded = TaskManager(self.manager.storage)
        self.assertIsNotNone(reloaded.get_task(task.id))


if __name__ == "__main__":
    unittest.main()
