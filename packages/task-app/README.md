# task-app

## Description

In today’s world, individuals often need to keep track of various tasks in a structured way. You are tasked with building a Task Manager that allows users to manage their tasks. The system should include user authentication, meaning each user has to log in with a username and password. Once logged in, users can create, view, update, and delete their tasks. Each user’s tasks should be stored separately, and only the authenticated user can access their tasks.

- Homepage: <https://github.com/scholarsmate/textual-examples>
- Author: Davin Shearer
- License: Apache-2.0

## Objectives

1. Design and implement a user authentication system (login and registration)
2. Create a task management system that allows users to :
Add, view, mark as completed, and delete tasks
3. Use file handling to store user credentials and tasks persistently
4. Create an interactive menu-driven interface to manage tasks

## Features

- ✅ Create, edit, delete, and toggle tasks
- 📝 Tasks include serial number, title, notes, and completion status
- 💾 Per-user CSV storage with JSON config (matching budget app pattern)
- 🔢 Auto-incrementing serial numbers for unique task IDs
- 📊 DataTable display showing all task details with status indicators
- 🎯 Keyboard shortcuts and toolbar UI matching budget app
- 🔐 Secure authentication with bcrypt
- 🔒 Optional data encryption (both CSV and config files)
- ✏️ Full CRUD operations
- ⚡ Auto-save on all operations
- 🔄 Sortable by serial number (ascending/descending)

## Install

From a local wheel or sdist build:

```powershell
pip install textual_task_app_*.whl
# or
pip install .
```

## Run

After install, use the console script:

```powershell
task-app
```

Alternatively (from the repo), run directly:

```powershell
python ./packages/task-app/src/task_app/main.py
```

## Screenshots

### Login Screen

![Task App Login Screen](images/task-login.svg)

### Registration Screen

![Task App Registration Screen](images/task-register.svg)

### Fresh Task View

![Task App Fresh Start](images/task-fresh.svg)

### Add Task

![Add New Task](images/task-add.svg)

### Add Task with Fields Populated

![Add Task with Data](images/task-add-populated.svg)

### Sort Tasks Ascending

![Sort Tasks in Ascending Order](images/task-sort-asc.svg)

### Edit Task

![Edit Task Dialog](images/task-edit.svg)

### Edit Task Complete

![Task Edit Completed](images/task-edit-complete.svg)

### Toggle Task Completion

![Toggle Task Completion Status](images/task-toggle.svg)

### Delete Task

![Delete Task Confirmation](images/task-delete.svg)

### Delete Task Complete

![Task Deletion Complete](images/task-delete-complete.svg)

### Sort Tasks Descending

![Sort Tasks in Descending Order](images/task-sort-desc.svg)

### Data Files

![Data Storage Structure](images/data.png)
