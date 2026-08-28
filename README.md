# Python CLI To-Do List Manager

## 1. Project Overview

This project is a command-line To-Do List Manager developed in Python.

The application allows a user to:

- Add tasks
- Remove tasks
- View all tasks
- Mark tasks as completed
- Save tasks so they remain available after restarting the program

The project focuses on modular design, input validation, error handling, documentation, and clean Python programming.

## 2. Requirements

- Python 3.10 or newer
- No external Python packages are required

The application uses only Python standard-library modules.

## 3. Project Structure

```text
week1_todo_cli/
│
├── todo_app.py
├── test_todo_app.py
├── README.md
└── tasks.json              # Created automatically after saving a task
```

## 4. Architecture

The application is divided into small responsibilities:

### `Task`
A data class representing an individual task.

### `TodoManager`
Responsible for:
- Loading tasks
- Saving tasks
- Adding tasks
- Removing tasks
- Marking tasks as completed
- Displaying tasks

### Input functions
`read_task_id()` validates task IDs entered by the user.

### CLI functions
`show_menu()` displays the available operations, while `main()` controls the application flow.

This separation makes the code easier to understand, maintain, and test.

## 5. Application Flow

```text
START
  |
  v
Load saved tasks
  |
  v
Display menu
  |
  +--> 1 Add task ------> Validate title --> Save --> Menu
  |
  +--> 2 Remove task ---> Validate ID ----> Save --> Menu
  |
  +--> 3 View tasks -----------------------> Menu
  |
  +--> 4 Complete task -> Validate ID ----> Save --> Menu
  |
  +--> 5 Exit
  |
  v
 END
```

## 6. How to Run

Open a terminal in the project folder.

Run:

```bash
python todo_app.py
```

If your system uses `python3`, run:

```bash
python3 todo_app.py
```

No installation command is needed because there are no external dependencies.

## 7. Example Usage

```text
===== TO-DO LIST MANAGER =====
1. Add task
2. Remove task
3. View tasks
4. Mark task as completed
5. Exit
==============================
Choose an option (1-5): 1
Enter task title: Complete Python assignment
Task added successfully.

Choose an option (1-5): 3

--- To-Do List ---
1. Complete Python assignment [○ Pending]
------------------

Choose an option (1-5): 4
Enter task ID: 1
Task marked as completed.

Choose an option (1-5): 3

--- To-Do List ---
1. Complete Python assignment [✓ Completed]
------------------
```

## 8. Error Handling

The application handles common invalid inputs gracefully:

- Empty task titles are rejected.
- Non-numeric task IDs are rejected.
- Zero and negative task IDs are rejected.
- Unknown task IDs produce an error message.
- Invalid menu options produce an error message.
- Missing data files are handled automatically.
- Invalid JSON data does not crash the application.

## 9. Data Persistence

Tasks are stored in `tasks.json`.

The file is created automatically when a task is added. This means tasks are not lost when the application is closed and opened again.

Example saved data:

```json
[
    {
        "id": 1,
        "title": "Complete Python assignment",
        "completed": true
    }
]
```

## 10. Testing

Run the automated tests with:

```bash
python -m unittest test_todo_app.py
```

Expected result:

```text
.....
----------------------------------------------------------------------
Ran 5 tests
OK
```

### Manual Test Scenarios

1. Select `1` and enter a normal task.
2. Select `3` and verify that the task appears.
3. Select `4` and enter the task ID.
4. Select `3` and verify that the task is marked completed.
5. Select `2` and remove the task.
6. Try an empty task title.
7. Try a non-numeric task ID such as `abc`.
8. Try an invalid menu option such as `9`.
9. Close and restart the application to verify that saved tasks remain.

## 11. Design Choices

- `dataclass` is used for a simple and readable task model.
- `TodoManager` encapsulates task operations instead of placing all logic inside `main()`.
- JSON was selected because it is lightweight, human-readable, and available in the Python standard library.
- Functions have single responsibilities to keep the program maintainable.
- Validation is performed before operations to prevent invalid data.
- Exceptions related to file access and malformed JSON are handled without terminating the application unexpectedly.

## 12. Future Improvements

Possible extensions include:

- Edit an existing task
- Search tasks
- Add due dates
- Add task priorities
- Filter completed/pending tasks
- Add categories
- Export tasks to CSV
- Add a graphical user interface
