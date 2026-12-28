import json
from pathlib import Path
import urllib.request
import urllib.error

APP_NAME = "SE101 - Engineering Studio I: Personal Productivity Manager"
APP_VERSION = "1.0"

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "tasks.json"
QUOTE_FILE = DATA_DIR / "fallback_quote.json"
QUOTE_API_URL = "https://dummyjson.com/quotes/random"

def load_tasks():
    """
    Load tasks from the JSON data file.

    Returns:
        list: A list of saved tasks.
              Returns an empty list if the file does not exist
              or contains invalid JSON.
    """
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Warning: The tasks file contains invalid JSON.")
        return []

def save_tasks(tasks):
    """
    Save the task list to the JSON data file.

    Args:
        tasks (list): The list of tasks to save.
    """
    DATA_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with DATA_FILE.open(
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            tasks,
            file,
            indent=2
        )

def fetch_quote():
    """
    Retrieve a random motivational quote from the external API.

    Returns:
        dict: A dictionary containing the quote and its author.
             Uses fallback data if the API request fails.
    """
    try:
        with urllib.request.urlopen(
            QUOTE_API_URL,
            timeout=5
        ) as response:
            data = json.loads(
                response.read().decode("utf-8")
            )

        quote = data.get("quote")
        author = data.get("author")

        if not isinstance(quote, str) or not quote.strip():
            raise ValueError("Invalid quote data")

        if not isinstance(author, str) or not author.strip():
            raise ValueError("Invalid author data")

        return {
            "quote": quote,
            "author": author
        }

    except (
        urllib.error.URLError,
        TimeoutError,
        json.JSONDecodeError,
        UnicodeDecodeError,
        ValueError
    ):
        print("API unavailable. Using fallback data.")
        return load_fallback_quote()

def load_fallback_quote():
    """
    Load a motivational quote from the local fallback JSON file.

    Returns:
        dict: A dictionary containing a quote and its author.
              Returns a default quote if the fallback file
              is unavailable or contains invalid data.
    """
    try:
        with QUOTE_FILE.open(
            "r",
            encoding="utf-8"
        ) as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid fallback data")

        quote = data.get("quote")
        author = data.get("author")

        if (
            not isinstance(quote, str)
            or not quote.strip()
            or not isinstance(author, str)
            or not author.strip()
        ):
            raise ValueError("Invalid fallback data")

        return {
            "quote": quote,
            "author": author
        }

    except (
        OSError,
        json.JSONDecodeError,
        ValueError
    ):
        return {
            "quote": "Keep learning and improving.",
            "author": "ES101"
        }

def show_daily_quote():
    """
    Display the daily motivational quote and its author.
    """
    quote_data = fetch_quote()

    print("\n===== Daily Motivation =====")
    print("Quote:", quote_data["quote"])
    print("Author:", quote_data["author"])
    print("===========================")

def show_startup_summary(tasks):
    """
    Display a summary of task statistics when the application starts.

    Args:
        tasks (list): The current list of tasks.
    """
    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks
        if task.get("completed", False)
    )
    pending_tasks = total_tasks - completed_tasks

    print("\n===== Startup Summary =====")
    print("Total tasks:", total_tasks)
    print("Completed tasks:", completed_tasks)
    print("Pending tasks:", pending_tasks)
    print("============================")

def show_menu():
    """
    Display the main menu and receive the user's selection.

    Returns:
        str: The selected menu option.
    """
    print("\n===== Task Manager =====")
    print("1. Add task")
    print("2. Display all tasks")
    print("3. Mark a task as completed")
    print("4. Remove a task")
    print("5. Search tasks")
    print("0. Exit")

    return input("Choose an option: ").strip()

def show_goodbye_message():
    """
    Display the application exit message.
    """
    print("Thank you for using the app!")

def validate_task_input(
    title,
    priority_text,
    hours_text
):
    """
    Validate the information entered for a new task.

    Args:
        title (str): The task title.
        priority_text (str): The task priority (1-3).
        hours_text (str): The estimated completion time.

    Returns:
        bool: True if all inputs are valid; otherwise False.
    """
    if not title:
        return False

    if not priority_text.isdigit():
        return False

    if not 1 <= int(priority_text) <= 3:
        return False

    try:
        hours = float(hours_text)
    except ValueError:
        return False

    if hours <= 0:
        return False

    return True

def add_task(tasks):
    """
    Collect task information, validate it, and add a new task.

    Args:
        tasks (list): The current list of tasks.
    """
    title = input("Enter task title: ").strip()
    category = input("Enter category: ").strip()

    priority_text = input(
        "Enter priority (1-3): "
    ).strip()

    hours_text = input(
        "Enter estimated hours: "
    ).strip()

    if not validate_task_input(
        title,
        priority_text,
        hours_text
    ):
        print("Invalid task information.")
        return

    estimated_hours = float(hours_text)

    next_id = max(
        [task["id"] for task in tasks],
        default=0
    ) + 1

    task = {
        "id": next_id,
        "title": title,
        "category": category,
        "priority": int(priority_text),
        "estimated_hours": estimated_hours,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully.")

def display_tasks(tasks):
    """
    Display all tasks with their details and completion status.

    Args:
        tasks (list): The list of tasks to display.
    """
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        print(
            f"ID: {task['id']} | "
            f"Title: {task['title']} | "
            f"Category: {task['category']} | "
            f"Priority: {task['priority']} | "
            f"Hours: {task['estimated_hours']} | "
            f"Status: {status}"
        )

def find_task_by_id(tasks, task_id):
    """
    Search for a task using its unique ID.

    Args:
        tasks (list): The list of tasks.
        task_id (int): The ID of the task to find.

    Returns:
        dict or None: The matching task if found; otherwise None.
    """
    for task in tasks:
        if task["id"] == task_id:
            return task

    return None

def mark_task_completed(tasks):
    """
    Mark an existing task as completed.

    Args:
        tasks (list): The current list of tasks.
    """
    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Invalid task ID.")
        return

    task = find_task_by_id(tasks, task_id)

    if task is None:
        print("Task not found.")
        return

    task["completed"] = True
    save_tasks(tasks)

    print("Task marked as completed!")

def remove_task(tasks):
    """
    Remove an existing task from the task list.

    Args:
        tasks (list): The current list of tasks.
    """
    try:
        task_id = int(input("Enter task ID to remove: "))
    except ValueError:
        print("Invalid task ID.")
        return

    task = find_task_by_id(tasks, task_id)

    if task is None:
        print("Task not found.")
        return

    tasks.remove(task)
    save_tasks(tasks)

    print("Task removed successfully!")

def search_tasks(tasks):
    """
    Find tasks by a keyword in the title.

    Args:
        tasks (list): The current list of tasks.
    """
    keyword = input("Enter keyword: ").strip().lower()

    if not keyword:
        print("Keyword cannot be empty.")
        return

    results = []

    for task in tasks:
        if keyword in task["title"].lower():
            results.append(task)

    display_tasks(results)

def main():
    """
    Run the main application workflow.

    Loads saved tasks, displays startup information,
    and manages the main menu loop until the user exits.
    """
    tasks = load_tasks()

    print(f"\nWelcome to {APP_NAME} v{APP_VERSION}")

    # API Integration
    show_daily_quote()

    # Automation
    show_startup_summary(tasks)

    while True:
        choice = show_menu()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            display_tasks(tasks)

        elif choice == "3":
            mark_task_completed(tasks)

        elif choice == "4":
            remove_task(tasks)

        elif choice == "5":
            search_tasks(tasks)
        
        elif choice == "0":
            show_goodbye_message()
            break

        else:
            print("Invalid choice. Please try again!")

if __name__ == "__main__":
    main()

