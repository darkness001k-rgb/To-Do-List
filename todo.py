def show_welcome_message():
    """Displays a welcome message and available commands."""
    print("Welcome to the To-Do List application!")
    print("Available commands: add <task>, list, remove <task_number>, exit")

def add_task(tasks, parts):
    """Adds a new task to the list."""
    if len(parts) > 1:
        task = parts[1]
        tasks.append(task)
        print(f"Task added: \"{task}\"")
    else:
        print("Error: Please specify the task to add (e.g., add do homework)")

def list_tasks(tasks):
    """Displays all tasks in the list."""
    if not tasks:
        print("Your to-do list is empty.")
    else:
        print("--- Your To-Do List ---")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
        print("-----------------------")

def remove_task(tasks, parts):
    """Removes a task from the list by its number."""
    if len(parts) > 1:
        try:
            task_number = int(parts[1])
            if 1 <= task_number <= len(tasks):
                removed_task = tasks.pop(task_number - 1)
                print(f"Task removed: \"{removed_task}\"")
            else:
                print("Error: Task number not found.")
        except ValueError:
            print("Error: Please provide a valid number (e.g., remove 1)")
    else:
        print("Error: Please specify the task number to remove (e.g., remove 1)")

def main():
    """
    Main function to run the command-line To-Do List application.
    """
    tasks = []  # A list to store the to-do items
    show_welcome_message()

    while True:
        # Get user input and remove leading/trailing whitespace
        user_input = input("> ").strip()

        if not user_input:
            continue  # If the user just hits Enter, loop again

        # Split the input into a command and an argument (at the first space)
        parts = user_input.split(" ", 1)
        command = parts[0].lower()  # Make the command case-insensitive

        if command == "add":
            add_task(tasks, parts)
        elif command == "list":
            list_tasks(tasks)
        elif command == "remove":
            remove_task(tasks, parts)
        elif command == "exit":
            print("Exiting the program...")
            break  # Exit the while loop
        else:
            print(f"Unknown command: \"{command}\"")


if __name__ == "__main__":
    main()
