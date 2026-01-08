# Simple To-Do List Application

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
        return [task.strip() for task in tasks]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")


def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.\n")
    else:
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
        print()


def add_task(tasks):
    task = input("Enter a new task: ")
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.\n")


def complete_task(tasks):
    view_tasks(tasks)
    try:
        task_number = int(input("Enter task number to mark as completed: "))
        completed_task = tasks.pop(task_number - 1)
        save_tasks(tasks)
        print(f"Task '{completed_task}' marked as completed.\n")
    except (IndexError, ValueError):
        print("Invalid task number.\n")


def main():
    tasks = load_tasks()

    while True:
        print("To-Do List Menu")
        print("1. View tasks")
        print("2. Add task")
        print("3. Complete task")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()

