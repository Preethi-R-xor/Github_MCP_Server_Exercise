# A small task tracker with intentional bugs for debugging practice.

tasks = []


def add_task(title, priority):
    task = {"title": title, "priority": priority, "done": False}
    tasks.append(task)
    print("Task added:", task["title"])


def list_tasks():
    if not tasks:
        print("No tasks yet.")
        return

    for index, task in enumerate(tasks):
        status = "done" if task["done"] else "not done"
        print(f"{index + 1}. {task['title']} ({status})")


def complete_task(task_number):
    if task_number < 1 or task_number > len(tasks):
        print("Invalid task number.")
        return
    tasks[task_number - 1]["done"] = True
    print("Task completed.")


def remove_task(task_number):
    if task_number < 1 or task_number > len(tasks):
        print("Invalid task number.")
        return
    tasks.pop(task_number - 1)
    print("Task removed.")


def show_summary():
    completed = sum(1 for task in tasks if task["done"] is True)
    print(f"Completed: {completed}")
    print(f"Remaining: {len(tasks) - completed}")


def main():
    while True:
        print("\nTask Tracker")
        print("1. Add task  2. List  3. Complete")
        print("4. Remove    5. Summary  6. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Task title: ")
            priority = input("Priority (low/medium/high): ")
            add_task(title, priority)
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            try:
                number = int(input("Task number: "))
            except ValueError:
                print("Invalid task number.")
                continue
            complete_task(number)
        elif choice == "4":
            try:
                number = int(input("Task number: "))
            except ValueError:
                print("Invalid task number.")
                continue
            remove_task(number)
        elif choice == "5":
            show_summary()
        elif choice == "6":
            break
        else:
            print("Unknown option.")


if __name__ == "__main__":
    main()
