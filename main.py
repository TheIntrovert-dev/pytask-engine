
"""Command-line interface for PyTask Engine."""

from src.task_manager import TaskManager


def display_task(task) -> None:
    print(f"\nTask ID:      {task.id}")
    print(f"Title:        {task.title}")
    print(f"Description:  {task.description}")
    print(f"Status:       {task.status.upper()}")
    print(f"Created at:   {task.created_at}")


def show_menu() -> None:
    print("\n================================")
    print("          PYTASK ENGINE")
    print("================================")
    print("1. Create Task")
    print("2. View All Tasks")
    print("3. View Task")
    print("4. Complete Task")
    print("5. Delete Task")
    print("6. Exit")


def main() -> None:
    try:
        manager = TaskManager()
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Could not load saved tasks: {error}")
        return

    print("Welcome to PyTask Engine.")

    while True:
        show_menu()
        choice = input("\nSelect an option: ").strip()

        try:
            if choice == "1":
                title = input("Task title: ")
                description = input("Description: ")

                task = manager.add_task(title, description)

                print("\nTask created successfully!")
                print(f"Task ID: {task.id}")
                print(f"Status: {task.status.upper()}")

            elif choice == "2":
                tasks = manager.list_tasks()

                if not tasks:
                    print("\nNo tasks have been created yet.")
                else:
                    print(f"\nYou have {len(tasks)} task(s):")

                    for task in tasks:
                        print(
                            f"- [{task.status.upper()}] "
                            f"{task.id} | {task.title}"
                        )

                input("\nPress Enter to return to the menu...")

            elif choice == "3":
                task_id = input("Enter task ID: ")
                task = manager.get_task(task_id)

                if task is None:
                    print("Task not found.")
                else:
                    display_task(task)

            elif choice == "4":
                task_id = input("Enter task ID to complete: ")
                task = manager.complete_task(task_id)

                if task is None:
                    print("Task not found.")
                else:
                    print(f"Task '{task.title}' marked as completed.")

            elif choice == "5":
                task_id = input("Enter task ID to delete: ")

                if manager.delete_task(task_id):
                    print("Task deleted successfully.")
                else:
                    print("Task not found.")

            elif choice == "6":
                print("Thank you for using PyTask Engine. Goodbye!")
                break

            else:
                print("Invalid option. Please select a number from 1 to 6.")

        except (ValueError, OSError, RuntimeError) as error:
            print(f"Operation failed: {error}")


if __name__ == "__main__":
    main()
