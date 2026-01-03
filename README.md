# TODOAPP CLI - Your Command-Line Task Manager

TODOAPP CLI is a powerful, local-first command-line task manager designed to boost your productivity and organization.

## ✨ Features

### 🚀 Organize with Ease
Categorize your tasks using custom priorities (high, medium, low) and tags.

```bash
# Set priority (high, medium, or low)
python src/todo.py add "Fix server issue" --priority high

# Assign multiple tags
python src/todo.py add "Purchase groceries" --tags "personal,shopping"
```

### 🔍 Efficient Task Discovery
Find tasks quickly using robust filtering, sorting, and search functions.

```bash
# Filter by status or priority
python src/todo.py list --filter status=pending
python src/todo.py list --filter priority=high

# Sort by due date or priority
python src/todo.py list --sort due_date

# Search tasks by keywords
python src/todo.py search "server"
```

### ⏰ Smart Deadlines
Effectively manage your schedule with due dates and recurring task options.

```bash
# Add a task with a specific due date
python src/todo.py add "Team Meeting" --due "2026-01-02"

# Set up a recurring task (daily, weekly, monthly)
python src/todo.py add "Weekly Team Sync" --due "2026-01-02" --recurrence weekly
```

### 🔔 Timely Notifications
Stay informed with system-level alerts for your important tasks.

```bash
# Start the background notification service
python src/todo.py notify-service
```

---

## 🛠️ Get Started

Follow these steps to set up and run the application:

```bash
pip install python-dateutil
python -m unittest discover tests/unit
python -m unittest discover tests/integration
```