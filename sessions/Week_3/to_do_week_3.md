
# A larger-scale Python programme 

Task To-Do list manager: 

You need to create a to-do list manager with the following functionalities: 

1.Initialize an empty list to store tasks. 

2.Implement a menu that allows the user to perform the following actions: 

- Add a new task to the list. 
- View the current tasks in the list. 
- Remove a task from the list. 
- Quit and exit the program. 

3.Use a while loop to repeatedly display the menu and handle user input. 

4.Create functions for adding, viewing, and removing tasks. 

5.Use conditionals to execute the appropriate function based on the user's choice. 

6.Display a message if the user tries to remove a task that doesn't exist. 

7.Exit the program when the user chooses to quit. 

---

A simple to-do list program using Python. Using variables, lists, input, loops, functions, and conditionals to build a basic but functional to-do list manager. 

---


### **Step 1:** Import necessary libraries

import time

### **Step 2:** Create a list to store tasks
tasks = []

### **Step 3:** Define a function that allows the users to:
    # Add a new task to the list. 
    # View the current tasks in the list. 
    # Remove a task from the list. 
    # Quit and exit the program. 

<br>

**Function to add a new task**

``` python
def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print(f"Task '{task}' has been added to the todo Successfully.")
```

<br>

**Function to view tasks**

``` python
def view_tasks():
    print("Current todo list tasks: ")
    if not tasks:
        print("The todo list is empty.")
    else:
        for i in range(0, len(tasks)):
            print(f"Task {i+1}: {tasks[i]}")
```

<br>

**Function to remove a task**

``` python
def remove_task():
    delete_task = int(input("Enter the task number to remove: ")) - 1
    # Confirm deletion
    confirm_delete = input("Are you sure you want to remove this task? (yes/no): ")
    if confirm_delete.lower() != 'yes':
        print("Task Deletion cancelled.")
    else:
        # Check if the task number is valid
        if delete_task >=0 and delete_task < len(tasks):
            remove_task = tasks.pop(delete_task)
            print(f"Task '{remove_task}' has been removed from the list successfully.")
        elif delete_task < 0 or delete_task >= len(tasks):
            print("Invalid task number. Please try again.")
```

<br>

**Function to quit the program**

```python
def quit_program():
    # Confirm exiting the program
    confirm_exit = input("Are you sure you want to quit the program (yes/n0): ")
    
    if confirm_exit.lower() != 'yes':
        print("Program exit cancelled.")
    else:
        print("You are exiting the program. It's sad to see you go, but we hope to see you again soon!")
        time.sleep(3)
        quit()
```

<br>

### Main function to manage the to-do list

```python
def todo_list_manager():
    print("\n To-Do List Manager:")
    print("1. Add a new task")
    print("2. View Current tasks in the list")
    print("3. Remove a task from the list")
    print("4. Quit and exit the program")

    select_option = input("Please select an option (1-4): ")
    if select_option == "1":
        add_task()
    elif select_option == "2":
        view_tasks()
    elif select_option == "3":
        remove_task()
    elif select_option == "4":
        quit_program()
    else:
        print("Invalid option. Please try again.")

# Loop to keep the program running until the user chooses to quit
while True:
    todo_list_manager()
    print("\n")  # Print a new line for better readability
```

<br>

Output when run:
```console
 To-Do List Manager:
1. Add a new task
2. View Current tasks in the list
3. Remove a task from the list   
4. Quit and exit the program     
Please select an option (1-4): 1 
Enter a new task: Submit OOP Assignment
Task 'Submit OOP Assignment' has been added to the todo Successfully.



 To-Do List Manager:
1. Add a new task
2. View Current tasks in the list
3. Remove a task from the list
4. Quit and exit the program
Please select an option (1-4): 1
Enter a new task: Submit OOP
Task 'Submit OOP' has been added to the todo Successfully.



 To-Do List Manager:
1. Add a new task
2. View Current tasks in the list
3. Remove a task from the list
4. Quit and exit the program
Please select an option (1-4): 2
Current todo list tasks: 
Task 1: Submit OOP Assignment
Task 2: Submit OOP
Total Tasks:  2



 To-Do List Manager:
1. Add a new task
2. View Current tasks in the list
3. Remove a task from the list
4. Quit and exit the program
Please select an option (1-4): 3
Enter the task number to remove: 2
Are you sure you want to remove this task? (yes/no): yes
Task 'Submit OOP' has been removed from the list successfully.



 To-Do List Manager:
1. Add a new task
2. View Current tasks in the list
3. Remove a task from the list
4. Quit and exit the program
Please select an option (1-4): 4
Are you sure you want to quit the program (yes/no): yes
You are exiting the program. It's sad to see you go, but we hope to see you again soon!
```

---

<br>

For full documentation on this week's ToDoApp code click [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week3/to_do_week_3.py)