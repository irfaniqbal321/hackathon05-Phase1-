---
id: "016"
title: "Enhance UI and add test tasks"
stage: refactor
date: 2026-01-03
surface: agent
model: gemini-2.0-flash-exp
feature: 001-cli-todo-app
branch: main
user: user
command: python src/todo.py list
labels: ["ui-improvement", "ascii-banner", "test-data"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml: |
 - src/cli.py
 - src/populate_tasks.py
tests_yaml: |
 - python src/todo.py list
---

# Prompt

Fix some issues in UI , its not looking good also change the ASCII banner style change it to "SmartToDo" and also  add some random tasks for testing. Add like 15 tasks

# Response

1. Updated `src/cli.py`:
   - Changed ASCII banner to "SmartToDo".
   - Improved `display_tasks` with colors, box-drawing characters, and better alignment.
2. Created `src/populate_tasks.py`:
   - Added 15 diverse tasks with different priorities, tags, and due dates.
3. Verified the changes by running the CLI and listing the tasks.
