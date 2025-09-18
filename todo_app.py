# Storage for tasks

tasks = []

# Functions

def display_menu():
    """Display the main menu options."""
    print("\n=== TO-DO LIST APP ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")


def add_task():
    """Add a new task to the list."""
    task = input("Enter a new task: ").strip()
    if task:
        tasks.append(task)
        print(f" Task added: {task}")
    else:
        print(" Task cannot be empty.")


def view_tasks():
    """Display all tasks."""
    if not tasks:
        print(" No tasks found.")
    else:
        print("\n--- Your Tasks ---")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


def delete_task():
    """Delete a task by its number."""
    if not tasks:
        print(" No tasks to delete.")
        return
    
    try:
        view_tasks()
        choice = int(input("Enter the task number to delete: "))
        if 1 <= choice <= len(tasks):
            removed = tasks.pop(choice - 1)
            print(f" Task deleted: {removed}")
        else:
            print(" Invalid task number.")
    except ValueError:
        print(" Please enter a valid number.")


# Main Loop

def main():
    """Run the To-Do List Application."""
    print(" Welcome to the To-Do List App!")

    while True:
        display_menu()
        try:
            choice = input("Choose an option (1-4): ").strip()

            if choice == "1":
                add_task()
            elif choice == "2":
                view_tasks()
            elif choice == "3":
                delete_task()
            elif choice == "4":
                print("👋 Goodbye! Thanks for using the To-Do List App.")
                break
            else:
                print(" Invalid choice. Please enter 1-4.")

        except Exception as e:
            print(f" An unexpected error occurred: {e}")

        finally:
            print("\n--- End of Action ---")


# Run the program

if __name__ == "__main__":
    main()
