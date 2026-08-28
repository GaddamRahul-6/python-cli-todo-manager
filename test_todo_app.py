"""Basic automated tests for the To-Do List Manager."""

import json
import tempfile
import unittest
from pathlib import Path

from todo_app import Task, TodoManager


class TodoManagerTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "tasks.json"
        self.manager = TodoManager(self.data_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_task(self):
        self.manager.add_task("Study Python")
        self.assertEqual(len(self.manager.tasks), 1)
        self.assertEqual(self.manager.tasks[0].title, "Study Python")

    def test_add_empty_task_is_rejected(self):
        self.manager.add_task("   ")
        self.assertEqual(len(self.manager.tasks), 0)

    def test_complete_task(self):
        self.manager.tasks.append(Task(1, "Write code"))
        self.manager.complete_task(1)
        self.assertTrue(self.manager.tasks[0].completed)

    def test_remove_task(self):
        self.manager.tasks.append(Task(1, "Temporary task"))
        self.manager.remove_task(1)
        self.assertEqual(len(self.manager.tasks), 0)

    def test_persistence(self):
        self.manager.add_task("Persistent task")
        new_manager = TodoManager(self.data_file)
        self.assertEqual(len(new_manager.tasks), 1)
        self.assertEqual(new_manager.tasks[0].title, "Persistent task")


if __name__ == "__main__":
    unittest.main()
