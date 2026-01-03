---
id: "017"
title: "Enable ANSI colors for Windows Console"
stage: refactor
date: 2026-01-03
surface: agent
model: gemini-2.0-flash-exp
feature: 001-cli-todo-app
branch: main
user: user
command: python src/todo.py list
labels: ["bugfix", "ui", "windows", "ansi-colors"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml: |
 - src/utils.py
 - src/todo.py
tests_yaml: |
 - python src/todo.py list
---

# Prompt

why output are like this      ←[0m
←[94m    ──────────────────────────────────────────────────────────────    ←[0m
...

# Response

The output was showing raw ANSI escape codes because the Windows Console (CMD/PowerShell) does not always have "Virtual Terminal Processing" enabled by default.

1. Added `enable_ansi()` function in `src/utils.py` using `ctypes` to enable this mode on Windows.
2. Updated `src/todo.py` to call `utils.enable_ansi()` at startup.

This should fix the color display and show the intended UI formatting.
