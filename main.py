import json
from datetime import datetime, timedelta

FILE_NAME = "tasks.json"

def load_tasks():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(tasks):
    desc = input("Enter task description: ")
    due = input("Enter due date (YYYY-MM-DD) or leave empty: ")
    task = {"desc": desc, "due": due, "status": "Pending"}
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added successfully!")

def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return
    print("\n--- Task List ---")
    for i, t in enumerate(tasks, start=1):
        print(f"{i}. {t['desc']} | Due: {t['due'] or 'N/A'} | Status: {t['status']}")

def mark_complete(tasks):
    view_tasks(tasks)
    idx = int(input("Enter task number to mark complete: ")) - 1
    if 0 <= idx < len(tasks):
        tasks[idx]["status"] = "Completed"
        save_tasks(tasks)
        print("✅ Task marked as completed!")
    else:
        print("Invalid task number.")

def delete_task(tasks):
    view_tasks(tasks)
    idx = int(input("Enter task number to delete: ")) - 1
    if 0 <= idx < len(tasks):
        tasks.pop(idx)
        save_tasks(tasks)
        print("🗑️ Task deleted!")
    else:
        print("Invalid task number.")

def main():
    tasks = load_tasks()
    while True:
        print("\n=== To-Do List Manager ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Completed")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_complete(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
