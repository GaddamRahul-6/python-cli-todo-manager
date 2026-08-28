"""
Week 1 Task: Python CLI To-Do List Manager

A small, modular command-line application for managing tasks.
Tasks are stored in a JSON file so they persist between runs.
"""

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import List


DATA_FILE = Path("tasks.json")


@dataclass
class Task:
    """Represents one task in the application."""
    id: int
    title: str
    completed: bool = False


class TodoManager:
    """Handles task operations and persistence."""

    def __init__(self, data_file: Path = DATA_FILE):
        self.data_file = data_file
        self.tasks: List[Task] = []
        self.load_tasks()

    def load_tasks(self) -> None:
        """Load tasks from JSON. Recover gracefully from invalid/missing data."""
        if not self.data_file.exists():
            self.tasks = []
            return

        try:
            with self.data_file.open("r", encoding="utf-8") as file:
                raw_tasks = json.load(file)

            self.tasks = [
                Task(
                    id=int(item["id"]),
                    title=str(item["title"]),
                    completed=bool(item.get("completed", False)),
                )
                for item in raw_tasks
            ]
        except (json.JSONDecodeError, OSError, KeyError, TypeError, ValueError):
            # Starting with an empty list is safer than crashing because of
            # a damaged data file.
            print("Warning: Could not read saved tasks. Starting with an empty list.")
            self.tasks = []

    def save_tasks(self) -> None:
        """Save all tasks to JSON."""
        try:
            with self.data_file.open("w", encoding="utf-8") as file:
                json.dump([asdict(task) for task in self.tasks], file, indent=4)
        except OSError as error:
            print(f"Error: Could not save tasks: {error}")

    def next_id(self) -> int:
        """Return the next available task ID."""
        return max((task.id for task in self.tasks), default=0) + 1

    def add_task(self, title: str) -> None:
        """Add a new task after validating its title."""
        title = title.strip()
        if not title:
            print("Error: Task title cannot be empty.")
            return

        self.tasks.append(Task(id=self.next_id(), title=title))
        self.save_tasks()
        print("Task added successfully.")

    def remove_task(self, task_id: int) -> None:
        """Remove a task by ID."""
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                self.save_tasks()
                print("Task removed successfully.")
                return

        print("Error: Task ID not found.")

    def complete_task(self, task_id: int) -> None:
        """Mark a task as completed."""
        for task in self.tasks:
            if task.id == task_id:
                if task.completed:
                    print("Task is already completed.")
                else:
                    task.completed = True
                    self.save_tasks()
                    print("Task marked as completed.")
                return

        print("Error: Task ID not found.")

    def view_tasks(self) -> None:
        """Display all tasks in a readable format."""
        if not self.tasks:
            print("\nNo tasks found.")
            return

        print("\n--- To-Do List ---")
        for task in self.tasks:
            status = "✓ Completed" if task.completed else "○ Pending"
            print(f"{task.id}. {task.title} [{status}]")
        print("------------------")


def read_task_id() -> int | None:
    """Read and validate a numeric task ID from the user."""
    value = input("Enter task ID: ").strip()

    try:
        task_id = int(value)
        if task_id <= 0:
            raise ValueError
        return task_id
    except ValueError:
        print("Error: Please enter a positive whole number.")
        return None


def show_menu() -> None:
    """Display the main CLI menu."""
    print("\n===== TO-DO LIST MANAGER =====")
    print("1. Add task")
    print("2. Remove task")
    print("3. View tasks")
    print("4. Mark task as completed")
    print("5. Exit")
    print("==============================")


def main() -> None:
    """Run the application loop."""
    manager = TodoManager()

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            manager.add_task(title)

        elif choice == "2":
            task_id = read_task_id()
            if task_id is not None:
                manager.remove_task(task_id)

        elif choice == "3":
            manager.view_tasks()

        elif choice == "4":
            task_id = read_task_id()
            if task_id is not None:
                manager.complete_task(task_id)

        elif choice == "5":
            print("Thank you for using the To-Do List Manager.")
            break

        else:
            print("Error: Invalid option. Please choose 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()
