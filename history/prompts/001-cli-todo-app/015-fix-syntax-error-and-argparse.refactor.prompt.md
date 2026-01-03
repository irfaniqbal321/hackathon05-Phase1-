---
id: "015"
title: "Fix syntax error and argparse setup in cli.py"
stage: refactor
date: 2026-01-03
surface: agent
model: gemini-2.0-flash-exp
feature: 001-cli-todo-app
branch: main
user: user
command: python todo.py
labels: ["bugfix", "syntax-error", "argparse", "cli"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml: |
 - src/cli.py
tests_yaml: |
 - python src/todo.py
---

# Prompt

C:\Users\hp\Desktop\Hackathon05-Phase1\src>python todo.py
Traceback (most recent call last):
  File "C:\Users\hp\Desktop\Hackathon05-Phase1\src\todo.py", line 8, in <module>
    from src import cli
  File "C:\Users\hp\Desktop\Hackathon05-Phase1\src\cli.py", line 7
    banner = r"""
             ^
SyntaxError: unterminated triple-quoted string literal (detected at line 152)

# Response

Fixed `SyntaxError` in `src/cli.py` by properly closing the triple-quoted string in `print_banner`.
Also fixed a subsequent `AttributeError` in `setup_parser` where `add_parser` was being called on the `ArgumentParser` instance instead of `add_subparsers`.

Verified the fix by running `python src/todo.py` which now correctly displays the banner and help message.

```