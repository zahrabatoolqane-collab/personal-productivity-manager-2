# Personal Productivity Manager

A command-line Python application for creating and managing tasks.

## Features
- Add tasks with title, category, priority and estimated hours
- Display all tasks and their status
- Mark tasks as completed
- Remove tasks by ID
- Validate user input
- Save and load tasks using JSON
- Show a startup summary
- Show a motivational quote (API with local fallback)
- Search tasks by title keyword (new feature)

## How to run
```
python main.py
```

## My individual feature: Search
**User need:** When the task list is long, it is hard to find one task.

**Requirement:** The user can find tasks by typing a keyword from the title.

**Acceptance criteria**
1. Entering a keyword shows every task whose title contains it, ignoring uppercase and lowercase.
2. If no title matches, the program shows "No tasks found."
3. If the keyword is empty, the program shows "Keyword cannot be empty."

**Data and functions:** the task list and each task's title; `search_tasks` and `display_tasks`.
