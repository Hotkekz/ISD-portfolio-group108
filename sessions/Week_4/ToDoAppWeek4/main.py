from task_list import TaskList 
from tasks import Task
from datetime import timedelta, datetime

def propagate_task_list(task_list: TaskList) -> TaskList:
    """Propagates a task list with some sample tasks. 
    
    Args: task_list (TaskList): Task list to propagate. 
    
    Returns: TaskList: The propagated task list. 
    """
    task_list.add_task("Buy groceries", "Buy groceries", datetime.now() - timedelta(days=4))
    task_list.add_task("Do laundry", "Do laundry", datetime.now() - timedelta(days=-2))
    task_list.add_task("Clean room", "Clean room", datetime.now() + timedelta(days=-1))
    task_list.add_task("Do homework", "Do homework", datetime.now() + timedelta(days=3))
    task_list.add_task("Walk dog", "Walk dog", datetime.now() + timedelta(days=5))
    task_list.add_task("Do dishes", "Do dishes", datetime.now() + timedelta(days=6))
    return task_list

def main() -> None:
    """Runs the main program loop."""
    
    # Ask the user for their name and greet them
    name = input("Enter your name: ")
    print(f"Welcome {name.upper()}!")
    
    # Create a new TaskList for the user
    task_list = TaskList(name)

    # Populate the task list with some sample tasks
    task_list = propagate_task_list(task_list)  

    # Start an infinite loop to show the menu until user chooses to exit
    while True:
        # Display the menu options
        print(f"\n To-Do List Menu - {task_list.owner}")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Mark Task As Completed")
        print("5. Change Task Title")
        print("6. Change Task Due Date")
        print("7. Change Task Description")
        print("8. View Overdue Tasks")
        print("9. Exit")

        # Get user choice
        choice = input("Select your option (1-9): ")

        # Handle each menu option
        if choice == "1":
            # Add a new task
            title = input("Enter a task title: ")
            desc = input("Task description: ")
            try:
                due_date = datetime.strptime(input("Due date (YYYY-MM-DD): "), "%Y-%m-%d")
                task_list.add_task(title, desc, due_date)
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD.")
        elif choice == "2":
            # Show all tasks
            task_list.view_tasks()
        elif choice == "3":
            # Remove a task by number
            try:
                ix = int(input("Enter task number to remove: ")) - 1
                task_list.remove_task(ix)
            except ValueError:
                print("Invalid input.")
        elif choice == "4":
            # Mark a task as completed
            task_list.mark_completed()
        elif choice == "5":
            # Change the title of a task
            task_list.change_title()
        elif choice == "6":
            # Change the due date of a task
            task_list.change_due_date()
        elif choice == "7":
            # Change the description of a task
            task_list.change_description()   
        elif choice == "8":
            # View overdue tasks
            task_list.view_overdue_tasks()
        elif choice == "9":
            # Confirm and exit the program
            task_list.confirm_exit()
        else:
            # Handle invalid menu choices
            print("Invalid option. Please try again.")

# Run the main function only if this file is executed directly
if __name__ == "__main__":
    main()

