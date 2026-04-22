# WEEK 4 

# CLASSES AND OBJECTS

This section explore — **object-oriented programming (OOP)**. Instead of just working with basic types like numbers and strings, OOP lets us build custom structures called **classes** that group related data and actions together. Think of a `class` as a recipe, and each object created from it as a dish made using that recipe.

In this section, we will learn how to define our own **classes**, create **objects** from them, and use **methods** to give those objects useful behavior. We will also learned how to keep our code clean and organized by splitting it into separate files (modules) and how to write clear explanations using docstrings and comments. 

These will not only make the code easier to understand but also prepare it for future growth and collaboration.

---

## Section 1: Python Classes


A **class** is a way to group related data and actions together in Python. It acts like a template for creating objects. Each object created from a class is called an **instance**.

---

Classes are used:

- To keep code organized
- To group functions and variables that belong together
- To model real-world things like students, cars, books, etc.


### Example Creating a Basic Class

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
```

- `class Person:` defines a new class called Person.

- `__init__`  is a special method that runs when a new object is created.

- `self.name` and `self.age` store the values given when creating the object.

<br>

---

### Exercise 1: Creating Classes and Initializing Objects

**Class Diagram**

![diagram 1](./images/diagram1.png)

<br>

In this exercise, we created two classes: **TaskList** and **Task**.

The **TaskList** class is like a manager that keeps track of multiple tasks. It has:

- an `owner` (the name of the user),

- a `list` called tasks that stores all task items.

- It also comes with some useful `methods`:

- **add_task()** – to add a new task.

- **remove_task()** –  to delete a task by its position,

- **view_tasks()** – to show all tasks,

- **list_options()** – to display menu choices and handle user input.

<br>

Each individual task is created using the Task class. At this stage, the Task class simply holds the task's name/title.

All class properties (called `instance variables`) like `owner` and `tasks` are set inside a special method called `__init__`, which runs automatically when a new `object` is created.

The structure helps keep the code clean, reusable, and easier to work with as we build more features later.

<br>

``` python
class TaskList:
    def __init__(self, owner: str) -> None:
        self.owner = owner.capitalize()  # capitalizes the user's name but just the first letter
        self.tasks: list[Task] = []      # list to store task objects

```

After setting up the `__init__` method, the `TaskList` class is now ready to hold data. It can store the owner's name and a list of tasks. 
This setup prepares the class to be used in real examples where objects (`TaskLists`) can be created for different users

After creating a `class`, we can create actual `objects` from it. 

Example:


```python
my_task_list = TaskList("John")
print(my_task_list.owner)
```

`my_task_list` is the object made from the `TaskList` class


<br>

### Testing Object Creation

```python
my_task_list = TaskList("Mary")
print(my_task_list.owner)

someone_else_task_list = TaskList("Dave")
print(someone_else_task_list.owner)
```

**The Output is:**

```console
MARY
DAVE
```

This shows that each `TaskList` object has its own unique data.

---

<br>

## Exercise 2: Adding Methods

A `class` can also have functions (called `methods`) that do actions using the data in the object.

The `TaskList` class has some attributes now, we can give it functionality by adding methods. 

---

### **Adding a Task**

A method called `add_task` will be created to add a new task to the list of tasks. Even though the `Task` class is not yet built, we can start by working with strings.

```python
class TaskList:
    def __init__(self, owner):
        self.owner = owner.upper()
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
```

- `self.owner` stores the owner’s name in uppercase.

- `self.tasks` is a list that will hold tasks.

- `add_task()` method adds a task to the list using .append().

**Note:** The self parameter must be used in every method of a class. It helps the method access the current object's data.

<br>

### **Removing a Task**

Add a method to remove a task by its position (index) in the list. This will be named remove_task.

```python
class TaskList:
    def __init__(self, owner):
        self.owner = owner.upper()
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, ix):
        if 0 <= ix < len(self.tasks):
            removed = self.tasks.pop(ix)
            print(f"Removed task: {removed}")
        else:
            print("Invalid index. No task removed.")
```

- ix is the index of the task to remove.

- pop(ix) removes and returns the item at that index.

- A check is added to avoid errors if the index is out of range

<br>

---
<br>

<u>**Task:** </u> Add the code to the view_tasks method. Rather than printing the tasks list directly, you should
iterate over the tasks list and print each task individually and also include its index. Hint: You can use a
for loop to iterate over the tasks list. (Hint 2: If you want to be very efficient, read up on the enumerate
function in Python https://sparkbyexamples.com/python/for-loop-enumerate-in-python/ )


**Code Snippet:** Updated `TaskList` class with `view_tasks()` method

```python
class TaskList:
    def __init__(self, owner):
        self.owner = owner.upper()
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, ix):
        if 0 <= ix < len(self.tasks):
            removed = self.tasks.pop(ix)
            print(f"Removed task: {removed}")
        else:
            print("Invalid index. No task removed.")

    def view_tasks(self):
        print(f"\n{self.owner}'s To-Do List:")
        if not self.tasks:
            print("No tasks found.")
        else:
            for i, task in enumerate(self.tasks):
                print(f"{i + 1}. {task}")
        print(f"Total tasks: {len(self.tasks)}")
```

We can then proceed to add the `list_options` method. The method will print various options that the user will use to interact with the task list and handles the user input. 

Add the `list_options` method to the `TaskList` class:


```python

def list_options(self):
    print("\n To-Do List Manager:")
    print("1. Add new task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Quit")

    select_option = input("Please select an option (1-4): ")
    if select_option == "1":
        title = input("Task title: ")
        self.add_task(title)
    elif select_option == "2":
        self.view_tasks()
    elif select_option == "3":
        self.remove_task()
    elif select_option == "4":
        # Confirm exiting the program
        confirm_exit = input("Are you sure you want to quit the program (yes/no): ")
        if confirm_exit.lower() != 'yes':
            print("Program exit cancelled.")
        else:
            print("You are exiting the program. It's sad to see you go, but we hope to see you again soon!")
            time.sleep(3)
            quit()
    else:
        print("Invalid option. Please try again.")

```

These methods allowed the user to interact with the to-do list from the terminal.

---

## Exercise 3: Testing The Functionality

Here, the `TaskList` class functionality will be tested by creating an instance and using the `list_options()` method to interact with the task list through a loop-based menu system.

```python
my_task_list = TaskList("Group 108")
print(f"Welcome {my_task_list.owner}!")
my_task_list.tasks = ["Do Homework", "Do Laundry", "Go Shopping"]
my_task_list.list_options()
print("\n")  # Print a new line for better readability
```

The Output is:

```console
Welcome GROUP 108!
To-Do List Manager:
1. Add new task
2. View tasks
3. Remove task
4. Quit
Please select an option (1-4): 2
Task 1: Do Homework 
Task 2: Do Laundry  
Task 3: Go Shopping 
Total Tasks:  3
...

 To-Do List Manager:
1. Add new task
2. View tasks
3. Remove task
4. Quit
Please select an option (1-4): 3
Enter task number to remove: 2
Are you sure you want to delete this task? (yes/no): yes
Removed task: 'Do Laundry'.

...
To-Do List Manager:
1. Add new task
2. View tasks
3. Remove task
4. Quit
Please select an option (1-4): 2
Task 1: Do Homework
Task 2: Go Shopping
Total Tasks:  2

...
 To-Do List Manager:
1. Add new task
2. View tasks
3. Remove task
4. Quit
Please select an option (1-4): 4
Are you sure you want to quit the program (yes/no): yes
You are exiting the program. It's sad to see you go, but we hope to see you again soon!

```

Tasks could be added, viewed, and removed interactively from the terminal.

---

## Exercise 4: Composition
Composition is a way to build more complex programs by combining smaller, reusable classes. In this case, we improve our `TaskList` program by creating a new class called ``Task``, which represents each individual task. This approach helps organize our code better and makes it easier to add more features.

Previously, ``tasks`` were stored as ``strings``. Now, instead of storing plain text in the list, we will store ``Task objects``.

---

<br>


**Task:** Define the Task class. The class should have one attribute called title. The __init__ method
should take one parameter called title which should be assigned to the title attribute of that object.

We begin by creating a simple Task class:

```python
class Task:
    def __init__(self, title):
        self.title = title
    def __str__(self):
        return f"Task: {self.title}"
```

The ``__str__()`` method gives a readable string when we print a task. 

<br>

Now we update ``add_task()`` so that instead of adding strings, it adds Task objects:

```python
def add_task(self, task):
    self.tasks.append(task)
```
We change the user input logic inside the menu to:

```python
if choice == "1":
    title = input("Enter a task title: ")
    task = Task(title)
    self.add_task(task)

```

This lets the user create a proper Task object each time they add a task.

The ``view_tasks()`` method now prints each Task object. Thanks to the ``__str__()`` method in Task, the output will be readable:

<br>

```python
def view_tasks(self):
    self.count = 0
    if not self.tasks:
        print("No tasks found.")
        return
    for task in self.tasks:  
        print(f"{self.count}. {task}") 
    print(f"Total Tasks:  {len(self.tasks)}")

```

---

<br>

**Task:** Change the code in the Task class accordingly and test the functionality.
You will need to add the completed attribute to the **__init__** method and set it to False. You will also
need to add the **mark_completed** method and the **change_title** method to the **Task** class, with
functionality as described above (and do not forget to add the completed attribute to the task’s
__str__ method). 


<br>

![diagram2](./images/diagram2.png)

<br>

The new Task class diagram has been extended to include: 

- A completed ```attribute (a boolean)```

- A method to ``mark a task as completed``

- A method to ``change the task title``

<br>
<br>

**Code Snippet to include the mark_completed method and change_title**


```python
class Task:
    def __init__(self, title):
        self.title = title  
        self.completed = False  

    def __str__(self):
        status = "Completed" if self.completed else "Not completed"
        return f"{self.title} - {status}"

    def mark_completed(self):
        self.completed = True 
        print(f"Task '{self.title}' marked as completed.")

    def change_title(self, new_title):
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'")

```

---

<br>

**Task:** Now that we have added the functionality to the Task class, we can provide options for the user
to utilize this functionality. For this, you will need to modify the `list_options` method in the
TaskList class.
Add the following options to the list_options method:
- Mark a task as completed
- Change the title of a task
Note: You will need to add additional if statements to the list_options method to handle the new
options


To use these new methods, we add two new choices to our menu (list_options() method):

```python
5. Mark a task as completed
6. Change the title of a task
```

**Code Snippet**

```python
def list_options(self):
    while True:
        print("\n To-Do List Menu")
        print("1. Add New Task")
        print("2. View Tasks")
        print("3. Remove a Task")
        print("4. Mark a Task as Completed")
        print("5. Change Task Title")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")
        if choice == "1":
            title = input("Enter a task title: ")
            self.add_task(title)
        elif choice == "2":
            self.view_tasks()
        elif choice == "3":
            self.view_tasks()
            try:
                ix = int(input("Enter task number to remove: ")) - 1
                self.remove_task(ix)
            except ValueError:
                print("Invalid input.")
        elif choice == "4":
            self.view_tasks()
                try:
                    ix = int(input("Enter task number to mark complete: ")) - 1
                    if 0 <= ix < len(self.tasks):
                        self.tasks[ix].mark_completed()
                    else:
                        print("Invalid number.")
                except ValueError:
                    print("Invalid input.")
        elif choice == "5":
            self.view_tasks()
                try:
                    ix = int(input("Enter task number to rename: ")) - 1
                    if 0 <= ix < len(self.tasks):
                        new_title = input("New title: ")
                        self.tasks[ix].change_title(new_title)
                    else:
                        print("Invalid number.")
                except ValueError:
                    print("Invalid input.")
        elif choice == "6":
            self.confirm_exit()
        else:
            print("Invalid option. Please try again.")

```

To test the added function, create an instance of the TaskList and call the list_options method.

```python
my_task_list = TaskList("Group 108")
my_task_list.tasks=[Task("Read"), Task("Work"), Task("Travel")]
my_task_list.list_options() # Start the task list manager
```

<br>
The Output is:


```console
To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title       
6. Quit
Select (1-6): 4

Your Tasks:
1. Read - Not completed
2. Work - Not completed
3. Travel - Not completed
Total Tasks: 3
Enter task number to mark complete: 1
Task 'Read' marked as completed.

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select (1-6): 2

Your Tasks:
1. Read - Completed
2. Work - Not completed
3. Travel - Not completed
Total Tasks: 3

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select (1-6): 5


Your Tasks:
1. Read - Completed
2. Work - Not completed
3. Travel - Not completed
Total Tasks: 3
Enter task number to rename: 2
New title: Rest
Changed title from 'Work' to 'Rest'.

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select (1-6): 2

Your Tasks:
1. Read - Completed
2. Rest - Not completed
3. Travel - Not completed
Total Tasks: 3

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select (1-6): 6

Are you sure you want to quit the program (yes/no): yes
You are exiting the program. It's sad to see you go, but we hope to see you again soon!

```

---

## 2: Python Libraries

A ```Python library``` is a collection of related modules. It contains bundles of code that can be used repeatedly in different programs. It makes Python Programming simpler and convenient for the programmer. As we don't need to write the same code again and again for different programs. Click https://www.geeksforgeeks.org/libraries-in-python/ for more information.

<br>

## Exercise 1: Adding Dates

![diagram3](./images/diagram3.png)


In this step, we extend the functionality of the `Task` class by adding two new attributes:

- `date_created`: stores the date and time a task was created.

- `date_due`: stores the deadline or due date of the task.

These attributes are useful for helping users track not only what needs to be done, but also when it was created and when it's due. Both values are stored using Python’s built-in ```datetime module```.

- To learn how to add dates to python codes effectively, click [here](https://docs.python.org/3/library/datetime.html)

- Before the `datetime` library can be used in the code, it has to be `imported` first.

**NOTE:** It is advisable to put all import statements at the top of the script.


```python
import datetime
```

After importing the `datetime` library, we can create `datetime` objects using the `datetime` class within it.

For example:

```python
date = datetime.datetime(2021, 1, 1, 12, 0)
date = datetime.datetime.strptime("2021-01-01 12:00", "%Y-%m-%d %H:%M")
```

The above example uses the `strptime` method from the `datetime` library. This method takes two parameters: the date as a string and the format of the date. You can find examples of this format [here](https://www.w3schools.com/python/python_datetime.asp)

---

<br>

**Task:** In the same format as above, add the option to change the due date of a task. It is most likely that
in your user options, you will need to add an additional option for editing a task, where you can group
the option to change the title and the due date

<br>

**Updated Task Class**

```python
# Import the datetime module to work with dates and times
import datetime

class Task:
    def __init__(self, title, due_date: datetime.date = datetime.datetime.now()):
        self.title = title  
        self.completed = False  
        self.date_created = datetime.datetime.now()          
        self.due_date = due_date if due_date else datetime.datetime.now()
        self.date_completed = datetime.datetime(1900, 1, 1)  

    def __str__(self):
       if self.completed:
            return f"Task: {self.title} (completed)"
       return f"Task: {self.title} Created: {self.date_created} Due: {self.due_date}"

    def mark_completed(self):
        self.completed = True
        self.date_completed = datetime.datetime.now() 
        print(f"Task '{self.title}' marked as completed on {self.date_completed.strftime('%Y-%m-%d %H:%M')}.")

    def change_title(self, new_title):
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'.")

    def change_due_date(self, new_due_date: datetime.datetime):
        self.due_date = new_due_date
        print(f"Task due date changed to '{self.due_date}'.")

```

- **date_created:**
This stores the exact date and time the task was created using ```datetime.datetime.now()```.

- **due_date:**
This is the date and time the task is expected to be completed. If no due date is provided, it automatically uses the current date and time as the default.

- **date_completed:**
This is set to a default old date (1900-01-01) to show that the task hasn’t been completed yet. When the task is marked as done, it updates to the current date and time.

- **In __str__:**
The __str__ method displays the date_created and due_date if the task is not completed. If it is completed, it shows only the title with "(completed)".

<br>

**Updated TaskList class:**

```python
class TaskList:
    def __init__(self, owner):
        self.owner = owner.upper()
        self.tasks: list[Task] = []

    def add_task(self, title):
        self.tasks.append(Task(title))
        print(f"Task '{title}' successfully added to the to-do list.")

    def remove_task(self, ix):
        if 0 <= ix < len(self.tasks):
            confirm = input("Are you sure you want to delete this task? (yes/no): ")
            if confirm.lower() == 'yes':
                removed = self.tasks.pop(ix)
                print(f"Removed task: '{removed.title}'.")
            else:
                print("Task deletion cancelled.")
        else:
            print("Invalid index.")

    def view_tasks(self):
        count = 1
        if not self.tasks:
            print("No tasks found.")
        else:
            print("\nYour Tasks:")
            for task in self.tasks:
                print(f"{count}. {task}")
                count += 1
        print(f"Total Tasks: {len(self.tasks)}")

    def list_options(self):
        """Loop-based menu to interact with the task list."""
        while True:
            print(f"\nTo-Do List Manager — {self.owner}")
            print("1. Add new task")
            print("2. View tasks")
            print("3. Remove task")
            print("4. Mark a task as completed")
            print("5. Change task title")
            print("6. Quit")

            choice = input("Select your option (1-6): ")
            if choice == "1":
                task = input("Task title: ")
                input_due_date = input("Enter due date (YYYY-MM-DD): ")
                date_object = datetime.datetime.strptime(input_due_date, "%Y-%m-%d")
                new_task = Task(task, date_object)
                self.tasks.append(new_task)
                print(f"Task '{task}' successfully added to the to-do list.")

            elif choice == "2":
                self.view_tasks()

            elif choice == "3":
                self.view_tasks()
                try:
                    ix = int(input("Enter task number to remove: ")) - 1
                    self.remove_task(ix)
                except ValueError:
                    print("Invalid input.")

            elif choice == "4":
                self.view_tasks()
                try:
                    ix = int(input("Enter task number to mark complete: ")) - 1
                    if 0 <= ix < len(self.tasks):
                        self.tasks[ix].mark_completed()
                    else:
                        print("Invalid number.")
                except ValueError:
                    print("Invalid input.")

            elif choice == "5":
                self.view_tasks()
                try:
                    ix = int(input("Enter task number to rename: ")) - 1
                    if 0 <= ix < len(self.tasks):
                        new_title = input("New title: ")
                        self.tasks[ix].change_title(new_title)
                        change_date = input("Do you want to change the due date? (yes/no): ")
                        if change_date.lower() == 'yes':
                            new_due_date = input("Enter new due date (YYYY-MM-DD): ")
                            self.tasks[ix].change_due_date(new_due_date)
                            print("Due date updated successfully.")
                    else:
                        print("Invalid number.")
                except ValueError:
                    print("Invalid input.")

            elif choice == "6":
                confirm_exit = input("Are you sure you want to quit? (yes/no): ")
                if confirm_exit.lower() == "yes":
                    print("Exiting...")
                    time.sleep(1)
                    exit()  # completely stops the program
                else:
                    print("Exit cancelled.")
            else:
                print("Invalid option. Please try again.")


```

<br>

**Task:** Once you have added the functionality to change the due date of a task, please test the
functionality. You want to ensure that your code works as expected. For example, if you change the due
date of a task, you want to ensure that the due date is actually changed and that you can add or edit the
tasks.

<br>

To test the TaskList class, create an instance and call the list_options method:

```python
my_task_list = TaskList("Group 108")
my_task_list.tasks=[Task("Read"), Task("Work"), Task("Travel")]
my_task_list.list_options() # Start the task list manager

```

<br>

The output is:

```console
To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title       
6. Quit
Select your option (1-6): 1
Task title: Submit Assignment
Enter due date (YYYY-MM-DD): 2025-06-25
Task 'Submit Assignment' successfully added to the to-do list.

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select your option (1-6): 2

Your Tasks:
1. Task: Read Created: 2025-06-25 23:49:25.352254 Due: 2025-06-25 23:49:25.352210
2. Task: Work Created: 2025-06-25 23:49:25.352259 Due: 2025-06-25 23:49:25.352210
3. Task: Travel Created: 2025-06-25 23:49:25.352261 Due: 2025-06-25 23:49:25.352210
4. Task: Submit Assignment Created: 2025-06-25 23:52:20.438581 Due: 2025-06-25 00:00:00
Total Tasks: 4

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select your option (1-6): 3

Your Tasks:
1. Task: Read Created: 2025-06-25 23:49:25.352254 Due: 2025-06-25 23:49:25.352210
2. Task: Work Created: 2025-06-25 23:49:25.352259 Due: 2025-06-25 23:49:25.352210
3. Task: Travel Created: 2025-06-25 23:49:25.352261 Due: 2025-06-25 23:49:25.352210
4. Task: Submit Assignment Created: 2025-06-25 23:52:20.438581 Due: 2025-06-25 00:00:00
Total Tasks: 4
Enter task number to remove: 3
Are you sure you want to delete this task? (yes/no): no
Task deletion cancelled.

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select your option (1-6): 2

Your Tasks:
1. Task: Read Created: 2025-06-25 23:49:25.352254 Due: 2025-06-25 23:49:25.352210
2. Task: Work Created: 2025-06-25 23:49:25.352259 Due: 2025-06-25 23:49:25.352210
3. Task: Travel Created: 2025-06-25 23:49:25.352261 Due: 2025-06-25 23:49:25.352210
4. Task: Submit Assignment Created: 2025-06-25 23:52:20.438581 Due: 2025-06-25 00:00:00
Total Tasks: 4

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select your option (1-6): 3

Your Tasks:
1. Task: Read Created: 2025-06-25 23:49:25.352254 Due: 2025-06-25 23:49:25.352210
2. Task: Work Created: 2025-06-25 23:49:25.352259 Due: 2025-06-25 23:49:25.352210
3. Task: Travel Created: 2025-06-25 23:49:25.352261 Due: 2025-06-25 23:49:25.352210
4. Task: Submit Assignment Created: 2025-06-25 23:52:20.438581 Due: 2025-06-25 00:00:00
Total Tasks: 4
Enter task number to remove: 2
Are you sure you want to delete this task? (yes/no): yes
Removed task: 'Work'.

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select your option (1-6): 2

Your Tasks:
1. Task: Read Created: 2025-06-25 23:49:25.352254 Due: 2025-06-25 23:49:25.352210
2. Task: Travel Created: 2025-06-25 23:49:25.352261 Due: 2025-06-25 23:49:25.352210
3. Task: Submit Assignment Created: 2025-06-25 23:52:20.438581 Due: 2025-06-25 00:00:00
Total Tasks: 3

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select your option (1-6): 4

Your Tasks:
1. Task: Read Created: 2025-06-25 23:49:25.352254 Due: 2025-06-25 23:49:25.352210
2. Task: Travel Created: 2025-06-25 23:49:25.352261 Due: 2025-06-25 23:49:25.352210
3. Task: Submit Assignment Created: 2025-06-25 23:52:20.438581 Due: 2025-06-25 00:00:00
Total Tasks: 3
Enter task number to mark complete: 1
Task 'Read' marked as completed on 2025-06-25 23:58.

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select your option (1-6): 2

Your Tasks:
1. Task 'Read' marked as completed on 2025-06-25 23:58.    
2. Task: Travel Created: 2025-06-25 23:49:25.352261 Due: 2025-06-25 23:49:25.352210
3. Task: Submit Assignment Created: 2025-06-25 23:52:20.438581 Due: 2025-06-25 00:00:00
Total Tasks: 3

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select your option (1-6): 5

Your Tasks:
1. Task 'Read' marked as completed on 2025-06-25 23:58.    
2. Task: Travel Created: 2025-06-25 23:49:25.352261 Due: 2025-06-25 23:49:25.352210
3. Task: Submit Assignment Created: 2025-06-25 23:52:20.438581 Due: 2025-06-25 00:00:00
Total Tasks: 3
Enter task number to rename: 2
New title: Work
Changed title from 'Travel' to 'Work'.
Do you want to change the due date? (yes/no): yes
Enter new due date (YYYY-MM-DD): 2025-07-25
Task due date changed to '2025-07-25'.
Due date updated successfully.

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select your option (1-6): 2

Your Tasks:
1. Task 'Read' marked as completed on 2025-06-25 23:58.    
2. Task: Work Created: 2025-06-25 23:49:25.352261 Due: 2025-07-25
3. Task: Submit Assignment Created: 2025-06-25 23:52:20.438Total Tasks: 3

...

To-Do List Manager — GROUP 108
1. Add new task
2. View tasks
3. Remove task
4. Mark a task as completed
5. Change task title
6. Quit
Select your option (1-6): 6
Are you sure you want to quit? (yes/no): yes
Exiting...
```

---

## Section 3:  Modularizing your Code
`Modularizing` codes in Python means organising program into smaller, manageable parts such as `functions`, `classes`, and `separate files or modules`. This approach makes code easier to read, test, and maintain and it is a very important aspect of programming.

By breaking down large blocks of code into reusable functions or grouping related tasks into classes, repetition is reduced and `clarity` is `improved`. 

It also becomes easier to debug, as issues can be traced to specific parts of the program. 
Additionally, modular code supports teamwork, allowing different people to work on different sections without conflict. 

---

## Exercise 1: Restructuring

**Task:** Create a new folder called `ToDoApp`. In this folder, create a new file called `main.py`. This will be the `main script`. 
Then create two new files called `tasks.py` and `task_list.py`. These will be our modules. 

Fill the `tasks.py` file with the `Task class` and the `task_list.py` file with the `TaskList class` code

Do not forget to import the `datetime library` in both modules. 

When you fill the TaskList you may also see a squiggly line under the Task class. This is because the Task class is not yet defined in the TaskList
module. It will be fixed by importing the Task class into the TaskList module. 

<br>

```
ToDoApp/
│
├── main.py
├── tasks.py       
└── task_list.py   
```


We separated the project into three files for better structure:

- **main.py:** as the main script, runs the program and handles user interaction
- **task_list.py:** contains the `TaskList` class
- **tasks.py:** contains the `Task` class 

<br>

Add the following import statement to the `top` of the `task_list.py` file

```python
import datetime
```

<br>

Since Tasklist depends on the Task class, add 

```python
from tasks import Task
```

<br>

**NOTE:** Add the necessary import statements at the `top` of the files (e.g., from tasks import Task) to fix any reference errors. This will help ensure the code runs smoothly and stays well-organized.


<br>

The **tasks.py** file, define the Task class:

```python

import datetime

class Task:
    def __init__(self, title, due_date: datetime.datetime):
        self.title = title  
        self.completed = False  
        self.date_created = datetime.datetime.now() 
        self.due_date = due_date  
        self.date_completed = datetime.datetime(1900, 1, 1)  

    def __str__(self):
        status = "Yes" if self.completed else "No" 
        completed_info = (
            f", Completed on: {self.date_completed.strftime('%Y-%m-%d %H:%M')}"
            if self.date_completed != datetime.datetime(1900, 1, 1) else ""
        )
        return (
            f"Task: {self.title} | Completed: {status}{completed_info} | "
            f"Created on: {self.date_created.strftime('%Y-%m-%d')} | "
            f"Due: {self.due_date.strftime('%Y-%m-%d')}"
        )

    def mark_completed(self):
        self.completed = True
        self.date_completed = datetime.datetime.now()  
        print(f"Task '{self.title}' marked as completed on {self.date_completed.strftime('%Y-%m-%d %H:%M')}.")

    def change_title(self, new_title: str):
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'.")

```

<br>

The **task_list.py** file, define the TaskList class:

```python
import time        
import datetime    
from tasks import Task       

class TaskList:
    def __init__(self, owner):
        self.owner = owner.capitalize()  
        self.tasks: list[Task] = []      

    def add_task(self, title, due_date):
        try:
            due = datetime.datetime.strptime(due_date, "%Y-%m-%d")
            task = Task(title, due)
            self.tasks.append(task)
            print(f"Task '{task.title}' added successfully on {task.date_created.strftime('%Y-%m-%d %H:%M')}.")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")

    def remove_task(self, ix):
        if 0 <= ix < len(self.tasks):
            confirm = input("Are you sure you want to delete this task? (yes/no): ")
            if confirm.lower() == 'yes':
                removed = self.tasks.pop(ix)
                print(f"Removed task: '{removed.title}'.")
            else:
                print("Task deletion cancelled.")
        else:
            print("Invalid index.")  

    def view_tasks(self):
        if not self.tasks:
            print("No tasks found.")
        else:
            for i, task in enumerate(self.tasks, 1):  
                print(f"{i}. {task}")  
        print(f"Total Tasks:  {len(self.tasks)}")

    def mark_completed(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to mark complete: ")) - 1
            if 0 <= index < len(self.tasks):
                self.tasks[index].mark_completed()
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")  

    def change_title(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to change title: ")) - 1
            if 0 <= index < len(self.tasks):
                new_title = input("New title: ")
                self.tasks[index].change_title(new_title)
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def change_due_date(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to change due date: ")) - 1
            if 0 <= index < len(self.tasks):
                new_due_date = datetime.datetime.strptime(input("New due date (YYYY-MM-DD): "), "%Y-%m-%d")
                self.tasks[index].due_date = new_due_date
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def confirm_exit(self) -> None:
        confirm = input("Are you sure you want to quit? (yes/no): ")
        if confirm.lower() == "yes":
            print("Exiting...")
            time.sleep(1)
            exit() 
        else:
            print("Exit cancelled.")

    def list_options():
        while True:
            print(f"\n To-Do List Menu - {task_list.owner}")
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Remove Task")
            print("4. Mark Task As Completed")
            print("5. Change Task Title")
            print("6. Change Task Due Date")
            print("7. Exit")

            choice = input("Select your option (1-7): ")
            if choice == "1":
                title = input("Enter a task title: ")
                due_date = input("Due date (YYYY-MM-DD): ")
                task_list.add_task(title, due_date)
            elif choice == "2":
                task_list.view_tasks()
            elif choice == "3":
                try:
                    ix = int(input("Enter task number to remove: ")) - 1
                    task_list.remove_task(ix)
                except ValueError:
                    print("Invalid input.")
            elif choice == "4":
                task_list.mark_completed()
            elif choice == "5":
                task_list.change_title()
            elif choice == "6":
                task_list.change_due_date()
            elif choice == "7":
                task_list.confirm_exit()
            else:
                print("Invalid option. Please try again.")

```

<br>

## **Exercise 2: Main()**

The next step is to create the `main.py` file, which will import only the `TaskList` class from the `task_list.py` file. There is no need to import the `Task` class in `main.py`, as it is already used internally by `TaskList`. 

When `main.py` is run from the command line, the condition `if __name__ == "__main__":` will be true, and the `main()` function will be called to start the task list manager.


So, we will have three files structured as follows:

<br>

**main.py**

```python

from tasklist import TaskList

def main():
task_list = TaskList("YOUR NAME")
task_list.list_options()

if __name__ == "__main__":
main()

```

<br>

**task_list.py**

```python
import time        
import datetime    
from tasks import Task       

class TaskList:
    def __init__(self, owner):
        self.owner = owner.capitalize()  
        self.tasks: list[Task] = []      

    def add_task(self, title, due_date):
        try:
            due = datetime.datetime.strptime(due_date, "%Y-%m-%d")
            task = Task(title, due)
            self.tasks.append(task)
            print(f"Task '{task.title}' added successfully on {task.date_created.strftime('%Y-%m-%d %H:%M')}.")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")

    def remove_task(self, ix):
        if 0 <= ix < len(self.tasks):
            confirm = input("Are you sure you want to delete this task? (yes/no): ")
            if confirm.lower() == 'yes':
                removed = self.tasks.pop(ix)
                print(f"Removed task: '{removed.title}'.")
            else:
                print("Task deletion cancelled.")
        else:
            print("Invalid index.")  

    def view_tasks(self):
        if not self.tasks:
            print("No tasks found.")
        else:
            for i, task in enumerate(self.tasks, 1):  
                print(f"{i}. {task}")  
        print(f"Total Tasks:  {len(self.tasks)}")

    def mark_completed(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to mark complete: ")) - 1
            if 0 <= index < len(self.tasks):
                self.tasks[index].mark_completed()
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")  

    def change_title(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to change title: ")) - 1
            if 0 <= index < len(self.tasks):
                new_title = input("New title: ")
                self.tasks[index].change_title(new_title)
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def change_due_date(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to change due date: ")) - 1
            if 0 <= index < len(self.tasks):
                new_due_date = datetime.datetime.strptime(input("New due date (YYYY-MM-DD): "), "%Y-%m-%d")
                self.tasks[index].due_date = new_due_date
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def confirm_exit(self):
        confirm = input("Are you sure you want to quit? (yes/no): ")
        if confirm.lower() == "yes":
            print("Exiting...")
            time.sleep(1)
            exit() 
        else:
            print("Exit cancelled.")

    def list_options():
        while True:
            print(f"\n To-Do List Menu - {task_list.owner}")
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Remove Task")
            print("4. Mark Task As Completed")
            print("5. Change Task Title")
            print("6. Change Task Due Date")
            print("7. Exit")

            choice = input("Select your option (1-7): ")
            if choice == "1":
                title = input("Enter a task title: ")
                due_date = input("Due date (YYYY-MM-DD): ")
                task_list.add_task(title, due_date)
            elif choice == "2":
                task_list.view_tasks()
            elif choice == "3":
                try:
                    ix = int(input("Enter task number to remove: ")) - 1
                    task_list.remove_task(ix)
                except ValueError:
                    print("Invalid input.")
            elif choice == "4":
                task_list.mark_completed()
            elif choice == "5":
                task_list.change_title()
            elif choice == "6":
                task_list.change_due_date()
            elif choice == "7":
                task_list.confirm_exit()
            else:
                print("Invalid option. Please try again.")
```

<br>

**tasks.py**

```python
import datetime

class Task:
    def __init__(self, title, due_date: datetime.datetime):
        self.title = title  
        self.completed = False  
        self.date_created = datetime.datetime.now() 
        self.due_date = due_date  
        self.date_completed = datetime.datetime(1900, 1, 1)  

    def __str__(self):
        status = "Yes" if self.completed else "No" 
        completed_info = (
            f", Completed on: {self.date_completed.strftime('%Y-%m-%d %H:%M')}"
            if self.date_completed != datetime.datetime(1900, 1, 1) else ""
        )
        return (
            f"Task: {self.title} | Completed: {status}{completed_info} | "
            f"Created on: {self.date_created.strftime('%Y-%m-%d')} | "
            f"Due: {self.due_date.strftime('%Y-%m-%d')}"
        )

    def mark_completed(self):
        self.completed = True
        self.date_completed = datetime.datetime.now()  
        print(f"Task '{self.title}' marked as completed on {self.date_completed.strftime('%Y-%m-%d %H:%M')}.")

    def change_title(self, new_title: str):
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'.")
```

<br>
<br>

---

**Task**: Test whether your code works as expected. You should be able to run the `main.py` file and see the 
options to interact with the task list

<br>

To run the Python file from the command line when there are many files in the directory:
1.  open your command line and navigate to the main project folder — in this case, ToDoApp. 

2. Once inside the folder, run the program by typing `python main.py` or `py main.py` in the terminal. Alternatively, you can click the green play button at the top right corner of the Visual Studio Code window

**NOTE**: The difference between py main.py and `python main.py` depends on your system setup:

- `python main.py` runs the Python interpreter directly. It works if python is correctly added to your system’s PATH.

- `py main.py` uses the Python launcher (on Windows) to automatically find and run the correct version of Python.

- Both commands do the same thing — they run your `main.py` file

<br>

The Output is:

```console
Enter your name: Group 108
Welcome GROUP 108!

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 1
Enter a task title: Submit Assignment
Task description: OOP
Due date (YYYY-MM-DD): 2025-07-25
Task 'Submit Assignment' added successfully on 2025-06-26 11:05.

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 2
1. Task: Submit Assignment | Completed: No | Created on: 2025-06-26 | Due: 2025-07-25 | Description: OOP
Total Tasks:  1

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 1
Enter a task title: Practice Exercises
Task description: OOP
Due date (YYYY-MM-DD): 2025-07-31
Task 'Practice Exercises' added successfully on 2025-06-26 
11:06.

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 2
1. Task: Submit Assignment | Completed: No | Created on: 2025-06-26 | Due: 2025-07-25 | Description: OOP
2. Task: Practice Exercises | Completed: No | Created on: 2025-06-26 | Due: 2025-07-31 | Description: OOP
Total Tasks:  2

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 4
1. Task: Submit Assignment | Completed: No | Created on: 2025-06-26 | Due: 2025-07-25 | Description: OOP
2. Task: Practice Exercises | Completed: No | Created on: 2025-06-26 | Due: 2025-07-31 | Description: OOP
Total Tasks:  2
Enter task number to mark complete: 2
Task 'Practice Exercises' marked as completed on 2025-06-26 11:07.

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 2
1. Task: Submit Assignment | Completed: No | Created on: 2025-06-26 | Due: 2025-07-25 | Description: OOP
2. Task: Practice Exercises | Completed: Yes, Completed on: 2025-06-26 11:07 | Created on: 2025-06-26 | Due: 2025-07-31 | Description: OOP
Total Tasks:  2

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 3
Enter task number to remove: 2
Are you sure you want to delete this task? (yes/no): yes
Removed task: 'Practice Exercises'.

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 2
1. Task: Submit Assignment | Completed: No | Created on: 2025-06-26 | Due: 2025-07-25 | Description: OOP
Total Tasks:  1

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 5
1. Task: Submit Assignment | Completed: No | Created on: 2025-06-26 | Due: 2025-07-25 | Description: OOP
Total Tasks:  1
Enter task number to change title: 1
New title: Submit Group Assignment
Changed title from 'Submit Assignment' to 'Submit Group Assignment'.

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 2
1. Task: Submit Group Assignment | Completed: No | Created on: 2025-06-26 | Due: 2025-07-25 | Description: OOP        
Total Tasks:  1

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 6
1. Task: Submit Group Assignment | Completed: No | Created 
on: 2025-06-26 | Due: 2025-07-25 | Description: OOP        
Total Tasks:  1
Enter task number to change due date: 1
New due date (YYYY-MM-DD): 2025-07-31

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 2
1. Task: Submit Group Assignment | Completed: No | Created on: 2025-06-26 | Due: 2025-07-31 | Description: OOP        
Total Tasks:  1

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 7
Are you sure you want to quit? (yes/no): no
Exit cancelled.

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): yes
Invalid option. Please try again.

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed  
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 7
Are you sure you want to quit? (yes/no): yes
Exiting...

```

---



<br>

## **Exercise 3: Refactoring**

`Refactoring` in Python is the process of improving the structure and readability of existing code without changing what the code does. It helps make the program cleaner, easier to maintain, and more organized.

For example, you can refactor by removing a method like `list_options()` from the `TaskList` class and moving its logic directly into the `main()` function. This keeps class responsibilities focused and puts user interaction where it belongs — in the main script. During this process, you may need to update references, such as changing `self.tasks` to `task_list.tasks`, and also import required modules like `datetime` into `main.py`. 

You can also create a new method in `main.py` to generate a starter list of tasks. This kind of refactoring makes the code simpler and better structured without affecting how the program runs.

To test the program, without manually always adding tasks, we will add the lines of codes to the main() function. This lines of codes will add some tasks to the task list

```python
def propagate_task_list(task_list):
    """Propagates a task list with some sample tasks.
    Args:
        task_list (TaskList): Task list to propagate.
    Returns:
        TaskList: The propagated task list.
    """
    task_list.add_task(Task("Buy groceries", datetime.datetime.now() - datetime.timedelta(days=4)))
    task_list.add_task(Task("Do laundry", datetime.datetime.now() - datetime.timedelta(days=-2)))
    task_list.add_task(Task("Clean room", datetime.datetime.now() + datetime.timedelta(days=-1)))
    task_list.add_task(Task("Do homework", datetime.datetime.now() + datetime.timedelta(days=3)))
    task_list.add_task(Task("Walk dog", datetime.datetime.now() + datetime.timedelta(days=5)))
    task_list.add_task(Task("Do dishes", datetime.datetime.now() + datetime.timedelta(days=6)))
    return task_list

```

<br>

**Sample codes**

**The tasks.py**

```python

import datetime

class Task:
    def __init__(self, title, due_date: datetime.datetime):
        self.title = title  
        self.completed = False  
        self.date_created = datetime.datetime.now() 
        self.due_date = due_date  
        self.date_completed = datetime.datetime(1900, 1, 1)  

    def __str__(self):
        status = "Yes" if self.completed else "No" 
        completed_info = (
            f", Completed on: {self.date_completed.strftime('%Y-%m-%d %H:%M')}"
            if self.date_completed != datetime.datetime(1900, 1, 1) else ""
        )
        return (
            f"Task: {self.title} | Completed: {status}{completed_info} | "
            f"Created on: {self.date_created.strftime('%Y-%m-%d')} | "
            f"Due: {self.due_date.strftime('%Y-%m-%d')}"
        )

    def mark_completed(self):
        self.completed = True
        self.date_completed = datetime.datetime.now()  
        print(f"Task '{self.title}' marked as completed on {self.date_completed.strftime('%Y-%m-%d %H:%M')}.")

    def change_title(self, new_title: str):
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'.")

```

<br>

**The task_list.py**

```python
import sys
import time        
import datetime    
from tasks import Task       

class TaskList:
    def __init__(self, owner):
        self.owner = owner.capitalize() 
        self.tasks: list[Task] = []      

    def add_task(self, title, due_date: datetime.datetime):
        task = Task(title, due_date)
        self.tasks.append(task)
        print(f"Task '{task.title}' added successfully on {task.date_created.strftime('%Y-%m-%d %H:%M')}.")
        
    def remove_task(self, ix):
        if 0 <= ix < len(self.tasks):
            confirm = input("Are you sure you want to delete this task? (yes/no): ")
            if confirm.lower() == 'yes':
                removed = self.tasks.pop(ix)
                print(f"Removed task: '{removed.title}'.")
            else:
                print("Task deletion cancelled.")
        else:
            print("Invalid index.") 

    def view_tasks(self):
        if not self.tasks:
            print("No tasks found.")
        else:
            for i, task in enumerate(self.tasks, 1): 
                print(f"{i}. {task}")  
        print(f"Total Tasks:  {len(self.tasks)}")

    def mark_completed(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to mark complete: ")) - 1
            if 0 <= index < len(self.tasks):
                self.tasks[index].mark_completed()
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.") 

    def change_title(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to change title: ")) - 1
            if 0 <= index < len(self.tasks):
                new_title = input("New title: ")
                self.tasks[index].change_title(new_title)
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def change_due_date(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to change due date: ")) - 1
            if 0 <= index < len(self.tasks):
                new_due_date = datetime.datetime.strptime(input("New due date (YYYY-MM-DD): "), "%Y-%m-%d")
                self.tasks[index].due_date = new_due_date
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def confirm_exit(self):
        confirm = input("Are you sure you want to quit? (yes/no): ")
        if confirm.lower() == "yes":
            print("Exiting...")
            time.sleep(1)
            sys.exit()  
        else:
            print("Exit cancelled.")


```

<br>

**main.py**

```python

from task_list import TaskList 
from tasks import Task
from datetime import timedelta, datetime

def propagate_task_list(task_list):
    task_list.add_task("Buy groceries", datetime.now() - timedelta(days=4))
    task_list.add_task("Do laundry", datetime.now() - timedelta(days=-2))
    task_list.add_task("Clean room",    datetime.now() + timedelta(days=-1))
    task_list.add_task("Do homework",   datetime.now() + timedelta(days=3))
    task_list.add_task("Walk dog",      datetime.now() + timedelta(days=5))
    task_list.add_task("Do dishes",     datetime.now() + timedelta(days=6))
    return task_list

def main():
    name = input("Enter your name: ")
    print(f"Welcome {name.upper()}!")
    
    task_list = TaskList(name)

    task_list = propagate_task_list(task_list)  

    while True:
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

        choice = input("Select your option (1-7: ")

        if choice == "1":
            title = input("Enter a task title: ")
            try:
                due_date = datetime.strptime(input("Due date (YYYY-MM-DD): "), "%Y-%m-%d")
                task_list.add_task(title, due_date)
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD.")
        elif choice == "2":
            task_list.view_tasks()
        elif choice == "3":
            try:
                ix = int(input("Enter task number to remove: ")) - 1
                task_list.remove_task(ix)
            except ValueError:
                print("Invalid input.")
        elif choice == "4":
            task_list.mark_completed()
        elif choice == "5":
            task_list.change_title()
        elif choice == "6":
            task_list.change_due_date()
        elif choice == "7:
            task_list.confirm_exit()
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()

```

<br>

**The Output will be:**

```console
Enter your name: Group 108
Welcome GROUP 108!
Task 'Buy groceries' added successfully on 2025-07-03 02:11.
Task 'Do laundry' added successfully on 2025-07-03 02:11.  
Task 'Clean room' added successfully on 2025-07-03 02:11.  
Task 'Do homework' added successfully on 2025-07-03 02:11. 
Task 'Walk dog' added successfully on 2025-07-03 02:11.    
Task 'Do dishes' added successfully on 2025-07-03 02:11.   

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7): 2
1. Task: Buy groceries | Completed: No | Created on: 2025-07-03 | Due: 2025-06-29 |
2. Task: Do laundry | Completed: No | Created on: 2025-07-03 | Due: 2025-07-05 |
3. Task: Clean room | Completed: No | Created on: 2025-07-03 | Due: 2025-07-02 |
4. Task: Do homework | Completed: No | Created on: 2025-07-03 | Due: 2025-07-06 |
5. Task: Walk dog | Completed: No | Created on: 2025-07-03 
| Due: 2025-07-08 |
6. Task: Do dishes | Completed: No | Created on: 2025-07-03 | Due: 2025-07-09 |
Total Tasks:  6

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Exit
Select your option (1-7):
```

<br>

---

<br>

## 4: Type checking and documenting code
### Exercise 1: Type Checking

Type checking helps ensure that the program uses the right kinds of data, such as using numbers where numbers are expected. While Python is a dynamically typed language and does not require you to declare variable types, it is good practice to add **type hints**. Type hints improve code readability, help catch errors early, and make your code easier for others to understand and check.

You can use [this](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html) simple cheat sheet as a guide when unsure how to write type hints in your code.


<br>

**Syntax**

```python
variable_name: type
```

---

<br>

**Task:** Ensure that all your classes and functions have type hints. If you are unsure about the type of a
variable, you can always use the **type()** function to check the type of a variable.
Therefore, add type hints for the return types of all methods and functions and for all parameters and
variables where possible:
- all methods in the **Task** class
- all methods in the **TaskList** classs
- the main function in the **main.py** file


**Note:** Depending on your computer setup, the follow part may not work smoothly. As typechecking before running code is optional (but recommended) you can skip this if you experience an error


**tasks.py**

```python
import datetime

class Task:

    def __init__(self, title: str, due_date: datetime.datetime) -> None:
        self.title = title  
        self.completed = False  
        self.date_created = datetime.datetime.now()  
        self.due_date = due_date  
        self.date_completed = datetime.datetime(1900, 1, 1)  

    def __str__(self) -> str:
        status = "Yes" if self.completed else "No"  
        completed_info = (
            f", Completed on: {self.date_completed.strftime('%Y-%m-%d %H:%M')}"
            if self.date_completed != datetime.datetime(1900, 1, 1) else ""
        )
        return (
            f"Task: {self.title} | Completed: {status}{completed_info} | "
            f"Created on: {self.date_created.strftime('%Y-%m-%d')} | "
            f"Due: {self.due_date.strftime('%Y-%m-%d')} | "
        )

    def mark_completed(self) -> None:
        self.completed = True
        self.date_completed = datetime.datetime.now()  
        print(f"Task '{self.title}' marked as completed on {self.date_completed.strftime('%Y-%m-%d %H:%M')}.")

    def change_title(self, new_title: str) -> None:
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'.")
```

<br>

**task_list.py**

```python
import datetime    
from tasks import Task       

class TaskList:

    def __init__(self, owner: str) -> None:
        self.owner = owner.capitalize()  
        self.tasks: list[Task] = []      

    def add_task(self, title: str, due_date: datetime.datetime) -> None:
        task = Task(title, due_date)
        self.tasks.append(task)
        print(f"Task '{task.title}' added successfully on {task.date_created.strftime('%Y-%m-%d %H:%M')}.")
        
    def remove_task(self, ix: int) -> None:
        if 0 <= ix < len(self.tasks):
            confirm = input("Are you sure you want to delete this task? (yes/no): ")
            if confirm.lower() == 'yes':
                removed = self.tasks.pop(ix)
                print(f"Removed task: '{removed.title}'.")
            else:
                print("Task deletion cancelled.")
        else:
            print("Invalid index.")  

    def view_tasks(self) -> None:
        if not self.tasks:
            print("No tasks found.")
            # return " "
        else:
            for i, task in enumerate(self.tasks, 1):  
                print(f"{i}. {task}")  
        print(f"Total Tasks:  {len(self.tasks)}")

    def mark_completed(self) -> None:
        self.view_tasks()
        try:
            index = int(input("Enter task number to mark complete: ")) - 1
            if 0 <= index < len(self.tasks):
                self.tasks[index].mark_completed()
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")  

    def change_title(self) -> None:
        self.view_tasks()
        try:
            index = int(input("Enter task number to change title: ")) - 1
            if 0 <= index < len(self.tasks):
                new_title = input("New title: ")
                self.tasks[index].change_title(new_title)
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def change_due_date(self) -> None:
        self.view_tasks()
        try:
            index = int(input("Enter task number to change due date: ")) - 1
            if 0 <= index < len(self.tasks):
                new_due_date = datetime.datetime.strptime(input("New due date (YYYY-MM-DD): "), "%Y-%m-%d")
                self.tasks[index].due_date = new_due_date
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def confirm_exit(self) -> None:
        confirm = input("Are you sure you want to quit? (yes/no): ")
        if confirm.lower() == "yes":
            print("Exiting...")
            time.sleep(1)
            sys.exit()  
        else:
            print("Exit cancelled.")

```

<br>

**main.py**

```python
from task_list import TaskList 
from tasks import Task
from datetime import timedelta, datetime

def propagate_task_list(task_list: TaskList) -> TaskList:
    task_list.add_task("Buy groceries", datetime.now() - timedelta(days=4))
    task_list.add_task("Do laundry", datetime.now() - timedelta(days=-2))
    task_list.add_task("Clean room",    datetime.now() + timedelta(days=-1))
    task_list.add_task("Do homework",   datetime.now() + timedelta(days=3))
    task_list.add_task("Walk dog",      datetime.now() + timedelta(days=5))
    task_list.add_task("Do dishes",     datetime.now() + timedelta(days=6))
    return task_list

def main() -> None:
    name = input("Enter your name: ")
    print(f"Welcome {name.upper()}!")
    
    task_list = TaskList(name)

    task_list = propagate_task_list(task_list)  

    while True:
        print(f"\n To-Do List Menu - {task_list.owner}")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Mark Task As Completed")
        print("5. Change Task Title")
        print("6. Change Task Due Date")
        print("7. Exit")

        choice = input("Select your option (1-7): ")

        if choice == "1":
            title = input("Enter a task title: ")
            try:
                due_date = datetime.strptime(input("Due date (YYYY-MM-DD): "), "%Y-%m-%d")
                task_list.add_task(title, due_date)
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD.")
        elif choice == "2":
            task_list.view_tasks()
        elif choice == "3":
            try:
                ix = int(input("Enter task number to remove: ")) - 1
                task_list.remove_task(ix)
            except ValueError:
                print("Invalid input.")
        elif choice == "4":
            task_list.mark_completed()
        elif choice == "5":
            task_list.change_title()
        elif choice == "6":
            task_list.change_due_date()
        elif choice == "7":
            task_list.confirm_exit()
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()

```

<br>

To check that the `type` hints were added correctedly, ``mypy tool`` is used. For more info on how to install it, click [here](https://mypy.readthedocs.io/en/stable/getting_started.html)

After installation, go to VS code and make sure the folder is selected in the terminal and run

```python
mypy --strict main.py
```

<br>

It will check whether the type hints were added correctly. If it was, a success message will be seen 

```console
POP Assignment\Week4\ToDoApp> py -m mypy --strict main.py   
Success: no issues found in 1 source file

```
---

<br>

## **Exercise 2: Docstrings and Comments**

Writing clear `documentation` helps others (and your future self) understand your code. In Python, the two main ways to do this are docstrings and comments.

- `Docstrings` explain what a class, function, or method does. They're placed right after the definition and written in triple quotes `("""...""")`.

- `Comments` `(using #)` are used to explain specific lines of code and why certain choices were made.

Good documentation makes your code easier to read, use, and maintain

To understand better how they are used and implemented, checkout this guide: [https://peps.python.org/pep-0257/].

<br>

**Task:** Add docstrings to all classes, functions and methods in your code. Ensure that you have included 
all the information that is required to understand the class, function or method. You do not need to add 
docstrings to the main.py file or the `__init__` and `__str__` methods of the Task and TaskList
classes. You should add comments sparingly and only use them to explain why you have done something in a 
certain way or it is not obvious what a certain part of your code does

<br>

**tasks.py**

```python
# Import the datetime module to work with dates and times
import datetime

class Task:
    """Represents a task in a to-do list."""

    def __init__(self, title: str, due_date: datetime.datetime) -> None:
        """
        Creates a new task with a title, due date

        Args:
            title (str): What the task is about.
            due_date (datetime): When the task should be finished.
        """
        self.title = title  # the name or title of the task
        self.completed = False  # task is not done yet
        self.date_created = datetime.datetime.now()  # time the task was created
        self.due_date = due_date  # when the task is due
        self.date_completed = datetime.datetime(1900, 1, 1)  # default value meaning "not yet completed"

    def __str__(self) -> str:
        """
        Returns a readable summary of the task.

        """
        status = "Yes" if self.completed else "No"  # show 'Yes' if completed
        # Show completed date only if task has been marked as done
        completed_info = (
            f", Completed on: {self.date_completed.strftime('%Y-%m-%d %H:%M')}"
            if self.date_completed != datetime.datetime(1900, 1, 1) else ""
        )
        return (
            f"Task: {self.title} | Completed: {status}{completed_info} | "
            f"Created on: {self.date_created.strftime('%Y-%m-%d')} | "
            f"Due: {self.due_date.strftime('%Y-%m-%d')} | "
        )

    def mark_completed(self) -> None:
        """
        Marks the task as completed.

        This also saves the exact date and time the task was marked as done.
        """
        self.completed = True
        self.date_completed = datetime.datetime.now()  # set the time it was completed
        print(f"Task '{self.title}' marked as completed on {self.date_completed.strftime('%Y-%m-%d %H:%M')}.")

    def change_title(self, new_title: str) -> None:
        """
        Updates the task's title.

        Args:
            new_title (str): The new title the user wants to use.
        """
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'.")

```

<br>

**task_list.py**

```python
# Import necessary modules
import datetime    # used to handle dates and times
from tasks import Task       # import the Task class from tasks.py

class TaskList:
    """Represents a user's list of tasks."""

    def __init__(self, owner: str) -> None:
        """
        Creates a task list for a specific user.
        The owner's name is saved and the task list starts empty.
        """
        self.owner = owner.capitalize()  # capitalizes the user's name but just the first letter
        self.tasks: list[Task] = []      # list to store task objects

    def add_task(self, title: str, due_date: datetime.datetime) -> None:
        """
        Adds a new task to the list.
        """
        task = Task(title, due_date)
        self.tasks.append(task)
        print(f"Task '{task.title}' added successfully on {task.date_created.strftime('%Y-%m-%d %H:%M')}.")
        
    def remove_task(self, ix: int) -> None:
        """
        Removes a task from the list using its number.
        User must confirm the removal before it's deleted.
        """
        if 0 <= ix < len(self.tasks):
            confirm = input("Are you sure you want to delete this task? (yes/no): ")
            if confirm.lower() == 'yes':
                removed = self.tasks.pop(ix)
                print(f"Removed task: '{removed.title}'.")
            else:
                print("Task deletion cancelled.")
        else:
            print("Invalid index.")  # index is out of range

    def view_tasks(self) -> None:
        """
        Shows all tasks in the list.
        If there are no tasks, it lets the user know.
        """
        if not self.tasks:
            print("No tasks found.")
            # return " "
        else:
            for i, task in enumerate(self.tasks, 1):  # numbers start at 1
                print(f"{i}. {task}")  # show task number and details
        print(f"Total Tasks:  {len(self.tasks)}")

    def mark_completed(self) -> None:
        """
        Lets the user mark a task as done.
        The task is updated with the current date as completed date.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to mark complete: ")) - 1
            if 0 <= index < len(self.tasks):
                self.tasks[index].mark_completed()
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")  # user didn't enter a number

    def change_title(self) -> None:
        """
        Allows the user to change the title of a task.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to change title: ")) - 1
            if 0 <= index < len(self.tasks):
                new_title = input("New title: ")
                self.tasks[index].change_title(new_title)
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def change_due_date(self) -> None:
        """
        Allows the user to change the due date of a task.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to change due date: ")) - 1
            if 0 <= index < len(self.tasks):
                new_due_date = datetime.datetime.strptime(input("New due date (YYYY-MM-DD): "), "%Y-%m-%d")
                self.tasks[index].due_date = new_due_date
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def confirm_exit(self) -> None:
        """
        Asks the user if they really want to exit the program.
        Exits if the user says yes, otherwise continues.
        """
        confirm = input("Are you sure you want to quit? (yes/no): ")
        if confirm.lower() == "yes":
            print("Exiting...")
            time.sleep(1)
            sys.exit()  # completely stops the program
        else:
            print("Exit cancelled.")

```

<br>

**main.py**

```python
from task_list import TaskList 
from tasks import Task
from datetime import timedelta, datetime

def propagate_task_list(task_list: TaskList) -> TaskList:
    """Propagates a task list with some sample tasks. 
    
    Args: task_list (TaskList): Task list to propagate. 
    
    Returns: TaskList: The propagated task list. 
    """
    task_list.add_task("Buy groceries", datetime.now() - timedelta(days=4))
    task_list.add_task("Do laundry", datetime.now() - timedelta(days=-2))
    task_list.add_task("Clean room",    datetime.now() + timedelta(days=-1))
    task_list.add_task("Do homework",   datetime.now() + timedelta(days=3))
    task_list.add_task("Walk dog",      datetime.now() + timedelta(days=5))
    task_list.add_task("Do dishes",     datetime.now() + timedelta(days=6))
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
        print("7. Exit")

        # Get user choice
        choice = input("Select your option (1-7): ")

        # Handle each menu option
        if choice == "1":
            # Add a new task
            title = input("Enter a task title: ")
            try:
                due_date = datetime.strptime(input("Due date (YYYY-MM-DD): "), "%Y-%m-%d")
                task_list.add_task(title, due_date)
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
            # Confirm and exit the program
            task_list.confirm_exit()
        else:
            # Handle invalid menu choices
            print("Invalid option. Please try again.")

# Run the main function only if this file is executed directly
if __name__ == "__main__":
    main()
```

<br>

To output the documentation, create a `doc.py` and type:

<br>

**doc.py**

```python
import main
import tasks
import task_list

help(main)
help(tasks)
help(task_list)

```

<br>

To run **doc.py**, in VS code terminal, type:

```python
python doc.py
```

<br>

The output will be:

```console
PS C:\Users\IJEOMA\Desktop\New folder\UWS\OOP Assignments\OOP Assignment\Week4\ToDoApp> py doc.py
Help on module main:

NAME
    main

FUNCTIONS
    main() -> None
        Runs the main program loop.

    propagate_task_list(task_list: task_list.TaskList) -> task_list.TaskList
        Propagates a task list with some sample tasks.-- Mo

        Args: task_list (TaskList): Task list to propagate.

        Returns: TaskList: The propagated task list.-- More

FILE
    c:\users\ijeoma\desktop\new folder\uws\oop assignments\

Help on module tasks:

NAME
    tasks - # Import the datetime module to work with dates and times

CLASSES
    builtins.object
        Task

    class Task(builtins.object)
     |  Task(title: str, due_date: datetime.datetime) -> None
     |
     |  Represents a task in a to-do list.
     |
     |  Methods defined here:
     |
     |  __init__(self, title: str, due_date: datetime.datetime) -> None
     |      Creates a new task with a title, due date      
     |
     |      Args:
     |          title (str): What the task is about.      
     |          due_date (datetime): When the task should be finished.
     |
     |  __str__(self) -> str
     |      Returns a readable summary of the task.       
     |
     |  change_title(self, new_title: str) -> None        
     |      Updates the task's title.
     |
     |      Args:
     |          new_title (str): The new title the user wants to use.
     |
     |  mark_completed(self) -> None
     |      Marks the task as completed.
     |
     |      This also saves the exact date and time the task was marked as done.
     |
     |  ----------------------------------------------------------------------
     |  Data descriptors defined here:
     |
     |  __dict__
     |      dictionary for instance variables
     |
     |  __weakref__
     |      list of weak references to the object

FILE
    c:\users\ijeoma\desktop\new folder\uws\oop assignments\oop assignment\week4\todoapp\tasks.py


Help on module task_list:

NAME
    task_list - # Import necessary modules

CLASSES
    builtins.object
        TaskList

    class TaskList(builtins.object)
     |  TaskList(owner: str) -> None
     |
     |  Represents a user's list of tasks.
     |
     |  Methods defined here:
     |
     |  __init__(self, owner: str) -> None
     |      Creates a task list for a specific user.       
     |      The owner's name is saved and the task list starts empty.
     |
     |  add_task(self, title: str, due_date: datetime.datetime) -> None
     |      Adds a new task to the list.
     |
     |  change_due_date(self) -> None
     |      Allows the user to change the due date of a task.
     |
     |  change_title(self) -> None
     |      Allows the user to change the title of a task.
     |
     |  confirm_exit(self) -> None
     |      Asks the user if they really want to exit the program.
     |      Exits if the user says yes, otherwise continues.
     |
     |  mark_completed(self) -> None
     |      Lets the user mark a task as done.
     |      The task is updated with the current date as completed date.
     |
     |  remove_task(self, ix: int) -> None
     |      Removes a task from the list using its number.
     |      User must confirm the removal before it's deleted.
     |
     |  view_overdue_tasks(self) -> None
     |      Shows tasks that are past their due date and no     |
     |      Shows all tasks in the list.
     |
     |  ----------------------------------------------------------------------
     |  Data descriptors defined here:
     |
     |  __dict__
     |      dictionary for instance variables
     |
     |  __weakref__
     |      list of weak references to the object

FILE
    c:\users\ijeoma\desktop\new folder\uws\oop assignments\oop assignment\week4\todoapp\task_list.py
```

<br>

---

<br>

## Portfolio Exercises

## Portfolio Exercise 1
Add a description attribute to the Task class. This should be a string that describes the task but is 
entirely optional for the user of your program to provide. For this, you should:
- add the description attribute to the Task class and allow for it to be passed as a parameter to the 
__init__ method.
- add a method called change_description that allows the user to change the description of a task
- change the __str__ method to include the description of the task
- change the main() function to allow the user to change the description of a task in choice 4 where the 
user can also change the title and due date of a task

---

<br>


![diagram 4](./images/diagram%204.png)

<br>


**tasks.py**

```python
# Import the datetime module to work with dates and times
import datetime

class Task:
    """Represents a task in a to-do list."""

    def __init__(self, title: str, due_date: datetime.datetime, description: str = "") -> None:
        """
        Creates a new task with a title, due date

        Args:
            title (str): What the task is about.
            due_date (datetime): When the task should be finished.
            description (str): A short explanation about the task (optional).

        """
        self.title = title  # the name or title of the task
        self.completed = False  # task is not done yet
        self.date_created = datetime.datetime.now()  # time the task was created
        self.due_date = due_date  # when the task is due
        self.date_completed = datetime.datetime(1900, 1, 1)  # default value meaning "not yet completed"
        self.description = description  # optional description of the task

    def __str__(self) -> str:
        """
        Returns a readable summary of the task.
        Shows if the task is completed, when it was created and due, and its description.
        """
        status = "Yes" if self.completed else "No"  # show 'Yes' if completed
        # Show completed date only if task has been marked as done
        completed_info = (
            f", Completed on: {self.date_completed.strftime('%Y-%m-%d %H:%M')}"
            if self.date_completed != datetime.datetime(1900, 1, 1) else ""
        )
        return (
            f"Task: {self.title} | Description: {self.description} | "
            f"Completed: {status}{completed_info} | "
            f"Created on: {self.date_created.strftime('%Y-%m-%d')} | "
            f"Due: {self.due_date.strftime('%Y-%m-%d')} "
        )

    def mark_completed(self) -> None:
        """
        Marks the task as completed.

        This also saves the exact date and time the task was marked as done.
        """
        self.completed = True
        self.date_completed = datetime.datetime.now()  # set the time it was completed
        print(f"Task '{self.title}' marked as completed on {self.date_completed.strftime('%Y-%m-%d %H:%M')}.")

    def change_title(self, new_title: str) -> None:
        """
        Updates the task's title.

        Args:
            new_title (str): The new title the user wants to use.
        """
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'.")

    def change_description(self, new_description: str) -> None:
        """
        Updates the task's description.

        Args:
            new_description (str): The new description the user wants to use.
        """
        old = self.description
        self.description = new_description
        print(f"Changed description from '{old}' to '{new_description}'.")

```

<br>

**task_list.py**

```python
# Import necessary modules
import time        # used to pause the program for a short time
import sys         # used to exit the program
import datetime    # used to handle dates and times
from tasks import Task       # import the Task class from tasks.py

class TaskList:
    """Represents a user's list of tasks."""

    def __init__(self, owner: str) -> None:
        """
        Creates a task list for a specific user.
        The owner's name is saved and the task list starts empty.
        """
        self.owner = owner.capitalize()  # capitalizes the user's name but just the first letter
        self.tasks: list[Task] = []      # list to store task objects

    def add_task(self, title: str, description: str, due_date: datetime.datetime) -> None:
        """
        Adds a new task to the list.
        """
        task = Task(title, due_date, description)
        self.tasks.append(task)
        print(f"Task '{task.title}' added successfully on {task.date_created.strftime('%Y-%m-%d %H:%M')}.")
        
    def remove_task(self, ix: int) -> None:
        """
        Removes a task from the list using its number.
        User must confirm the removal before it's deleted.
        """
        if 0 <= ix < len(self.tasks):
            confirm = input("Are you sure you want to delete this task? (yes/no): ")
            if confirm.lower() == 'yes':
                removed = self.tasks.pop(ix)
                print(f"Removed task: '{removed.title}'.")
            else:
                print("Task deletion cancelled.")
        else:
            print("Invalid index.")  # index is out of range

    def view_tasks(self) -> None:
        """
        Shows all tasks in the list.
        If there are no tasks, it lets the user know.
        """
        if not self.tasks:
            print("No tasks found.")
            # return " "
        else:
            for i, task in enumerate(self.tasks, 1):  # numbers start at 1
                print(f"{i}. {task}")  # show task number and details
        print(f"Total Tasks:  {len(self.tasks)}")

    def mark_completed(self) -> None:
        """
        Lets the user mark a task as done.
        The task is updated with the current date as completed date.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to mark complete: ")) - 1
            if 0 <= index < len(self.tasks):
                self.tasks[index].mark_completed()
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")  # user didn't enter a number

    def change_title(self) -> None:
        """
        Allows the user to change the title of a task.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to change title: ")) - 1
            if 0 <= index < len(self.tasks):
                new_title = input("New title: ")
                self.tasks[index].change_title(new_title)
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def change_due_date(self) -> None:
        """
        Allows the user to change the due date of a task.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to change due date: ")) - 1
            if 0 <= index < len(self.tasks):
                new_due_date = datetime.datetime.strptime(input("New due date (YYYY-MM-DD): "), "%Y-%m-%d")
                self.tasks[index].due_date = new_due_date
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def change_description(self) -> None:
        """
        Allows the user to change the description of a task.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to change description: ")) - 1
            if 0 <= index < len(self.tasks):
                new_desc = input("New description: ")
                self.tasks[index].change_description(new_desc)
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def confirm_exit(self) -> None:
        """
        Asks the user if they really want to exit the program.
        Exits if the user says yes, otherwise continues.
        """
        confirm = input("Are you sure you want to quit? (yes/no): ")
        if confirm.lower() == "yes":
            print("Exiting...")
            time.sleep(1)
            sys.exit()  # completely stops the program
        else:
            print("Exit cancelled.")

```

<br>

**main.py**

```python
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
        print("8. Exit")

        # Get user choice
        choice = input("Select your option (1-8): ")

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
            # Confirm and exit the program
            task_list.confirm_exit()
        else:
            # Handle invalid menu choices
            print("Invalid option. Please try again.")

# Run the main function only if this file is executed directly
if __name__ == "__main__":
    main()

```

The output is

```console
Enter your name: group 108
Welcome GROUP 108!
Task 'Buy groceries' added successfully on 2025-07-03 03:43.
Task 'Do laundry' added successfully on 2025-07-03 03:43.   
Task 'Clean room' added successfully on 2025-07-03 03:43.   
Task 'Do homework' added successfully on 2025-07-03 03:43.  
Task 'Walk dog' added successfully on 2025-07-03 03:43.     
Task 'Do dishes' added successfully on 2025-07-03 03:43.    

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. Exit
Select your option (1-8): 7
1. Task: Buy groceries | Description: Buy groceries | Completed: No | Created on: 2025-07-03 | Due: 2025-06-29
2. Task: Do laundry | Description: Do laundry | Completed: No | Created on: 2025-07-03 | Due: 2025-07-05
3. Task: Clean room | Description: Clean room | Completed: No | Created on: 2025-07-03 | Due: 2025-07-02
4. Task: Do homework | Description: Do homework | Completed: 
No | Created on: 2025-07-03 | Due: 2025-07-06
5. Task: Walk dog | Description: Walk dog | Completed: No | Created on: 2025-07-03 | Due: 2025-07-08
6. Task: Do dishes | Description: Do dishes | Completed: No | Created on: 2025-07-03 | Due: 2025-07-09
Total Tasks:  6
Enter task number to change description: 1

New description: Buy groceries from Tesco
Changed description from 'Buy groceries' to 'Buy groceries from Tesco'.

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. Exit
Select your option (1-8): 2
1. Task: Buy groceries | Description: Buy groceries from Tesco | Completed: No | Created on: 2025-07-03 | Due: 2025-06-29 
2. Task: Do laundry | Description: Do laundry | Completed: No | Created on: 2025-07-03 | Due: 2025-07-05
3. Task: Clean room | Description: Clean room | Completed: No | Created on: 2025-07-03 | Due: 2025-07-02
4. Task: Do homework | Description: Do homework | Completed: 
No | Created on: 2025-07-03 | Due: 2025-07-06
5. Task: Walk dog | Description: Walk dog | Completed: No | Created on: 2025-07-03 | Due: 2025-07-08
6. Task: Do dishes | Description: Do dishes | Completed: No | Created on: 2025-07-03 | Due: 2025-07-09
Total Tasks:  6

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. Exit
Select your option (1-8):
```
<br>


## Portfolio Exercise 2

Add a method to the TaskList class that allows the user to view all overdue tasks. For this, you 
should:
- add a method called view_overdue_tasks that prints all tasks that are overdue based on the 
current date.
- change the main() function to allow the user to view all overdue tasks in an additional choice

<br><br>

![diagram 5](./images/diagram5.png)


<br>

**tasks.py**


```python
# Import the datetime module to work with dates and times
import datetime

class Task:
    """Represents a task in a to-do list."""

    def __init__(self, title: str, due_date: datetime.datetime, description: str = "") -> None:
        """
        Creates a new task with a title, due date

        Args:
            title (str): What the task is about.
            due_date (datetime): When the task should be finished.
            description (str): A short explanation about the task (optional).

        """
        self.title = title  # the name or title of the task
        self.completed = False  # task is not done yet
        self.date_created = datetime.datetime.now()  # time the task was created
        self.due_date = due_date  # when the task is due
        self.date_completed = datetime.datetime(1900, 1, 1)  # default value meaning "not yet completed"
        self.description = description  # optional description of the task

    def __str__(self) -> str:
        """
        Returns a readable summary of the task.
        Shows if the task is completed, when it was created and due, and its description.
        """
        status = "Yes" if self.completed else "No"  # show 'Yes' if completed
        # Show completed date only if task has been marked as done
        completed_info = (
            f", Completed on: {self.date_completed.strftime('%Y-%m-%d %H:%M')}"
            if self.date_completed != datetime.datetime(1900, 1, 1) else ""
        )
        return (
            f"Task: {self.title} | Description: {self.description} | "
            f"Completed: {status}{completed_info} | "
            f"Created on: {self.date_created.strftime('%Y-%m-%d')} | "
            f"Due: {self.due_date.strftime('%Y-%m-%d')} "
        )

    def mark_completed(self) -> None:
        """
        Marks the task as completed.

        This also saves the exact date and time the task was marked as done.
        """
        self.completed = True
        self.date_completed = datetime.datetime.now()  # set the time it was completed
        print(f"Task '{self.title}' marked as completed on {self.date_completed.strftime('%Y-%m-%d %H:%M')}.")

    def change_title(self, new_title: str) -> None:
        """
        Updates the task's title.

        Args:
            new_title (str): The new title the user wants to use.
        """
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'.")

    def change_description(self, new_description: str) -> None:
        """
        Updates the task's description.

        Args:
            new_description (str): The new description the user wants to use.
        """
        old = self.description
        self.description = new_description
        print(f"Changed description from '{old}' to '{new_description}'.")

```

<br>

**task_list.py**

```python
# Import necessary modules
import time        # used to pause the program for a short time
import sys         # used to exit the program
import datetime    # used to handle dates and times
from tasks import Task       # import the Task class from tasks.py

class TaskList:
    """Represents a user's list of tasks."""

    def __init__(self, owner: str) -> None:
        """
        Creates a task list for a specific user.
        The owner's name is saved and the task list starts empty.
        """
        self.owner = owner.capitalize()  # capitalizes the user's name but just the first letter
        self.tasks: list[Task] = []      # list to store task objects

    def add_task(self, title: str, description: str, due_date: datetime.datetime) -> None:
        """
        Adds a new task to the list.
        """
        task = Task(title, due_date, description)
        self.tasks.append(task)
        print(f"Task '{task.title}' added successfully on {task.date_created.strftime('%Y-%m-%d %H:%M')}.")
        
    def remove_task(self, ix: int) -> None:
        """
        Removes a task from the list using its number.
        User must confirm the removal before it's deleted.
        """
        if 0 <= ix < len(self.tasks):
            confirm = input("Are you sure you want to delete this task? (yes/no): ")
            if confirm.lower() == 'yes':
                removed = self.tasks.pop(ix)
                print(f"Removed task: '{removed.title}'.")
            else:
                print("Task deletion cancelled.")
        else:
            print("Invalid index.")  # index is out of range

    def view_tasks(self) -> None:
        """
        Shows all tasks in the list.
        If there are no tasks, it lets the user know.
        """
        if not self.tasks:
            print("No tasks found.")
            # return " "
        else:
            for i, task in enumerate(self.tasks, 1):  # numbers start at 1
                print(f"{i}. {task}")  # show task number and details
        print(f"Total Tasks:  {len(self.tasks)}")

    def mark_completed(self) -> None:
        """
        Lets the user mark a task as done.
        The task is updated with the current date as completed date.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to mark complete: ")) - 1
            if 0 <= index < len(self.tasks):
                self.tasks[index].mark_completed()
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")  # user didn't enter a number

    def change_title(self) -> None:
        """
        Allows the user to change the title of a task.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to change title: ")) - 1
            if 0 <= index < len(self.tasks):
                new_title = input("New title: ")
                self.tasks[index].change_title(new_title)
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def change_due_date(self) -> None:
        """
        Allows the user to change the due date of a task.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to change due date: ")) - 1
            if 0 <= index < len(self.tasks):
                new_due_date = datetime.datetime.strptime(input("New due date (YYYY-MM-DD): "), "%Y-%m-%d")
                self.tasks[index].due_date = new_due_date
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def change_description(self) -> None:
        """
        Allows the user to change the description of a task.
        """
        self.view_tasks()
        try:
            index = int(input("Enter task number to change description: ")) - 1
            if 0 <= index < len(self.tasks):
                new_desc = input("New description: ")
                self.tasks[index].change_description(new_desc)
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    def view_overdue_tasks(self) -> None:
        """
        Shows tasks that are past their due date and not yet completed.
        """
        today = datetime.datetime.now()
        overdue = [task for task in self.tasks if task.due_date < today and not task.completed]
        if overdue:
            print("Overdue tasks:")
            for task in overdue:
                print(task)
        else:
            print("No overdue tasks.")

    def confirm_exit(self) -> None:
        """
        Asks the user if they really want to exit the program.
        Exits if the user says yes, otherwise continues.
        """
        confirm = input("Are you sure you want to quit? (yes/no): ")
        if confirm.lower() == "yes":
            print("Exiting...")
            time.sleep(1)
            sys.exit()  # completely stops the program
        else:
            print("Exit cancelled.")

```

<br>

**main.py**

```python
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

```

<br>

**The output is:**

```console
Enter your name: group 108
Welcome GROUP 108!
Task 'Buy groceries' added successfully on 2025-07-03 03:54.
Task 'Do laundry' added successfully on 2025-07-03 03:54.   
Task 'Clean room' added successfully on 2025-07-03 03:54.   
Task 'Do homework' added successfully on 2025-07-03 03:54.  
Task 'Walk dog' added successfully on 2025-07-03 03:54.     
Task 'Do dishes' added successfully on 2025-07-03 03:54.    

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9): 8
Overdue tasks:
Task: Buy groceries | Description: Buy groceries | Completed: No | Created on: 2025-07-03 | Due: 2025-06-29
Task: Clean room | Description: Clean room | Completed: No | 
Created on: 2025-07-03 | Due: 2025-07-02

 To-Do List Menu - Group 108
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9):

```

<br>

---

<br>

## Conclusion

In Week 4, we focus on learning how to use **classes and objects** in Python. A class is like a plan or template for something, and an object is what is made from that plan. For example, a `Task` class can be used to create many task objects, each with its own title and due date.

Using classes helps keep code neat and organized. Instead of writing the same code over and over, a class can group related information and actions together. This makes it easier to build bigger programs.

The exercises showed how to:

- Create a class using the `class` keyword  
- Use the `__init__` method to set up data when making a new object  
- Add methods to a class to do things like mark a task as complete or change its title  
- Build a `TaskList` class to manage many tasks at once  
- Use functions inside classes to add, remove, and show tasks  

This way of coding is called **object-oriented programming (OOP)**. It helps make programs easier to understand, fix, and grow. 

--- 
<br>


You can see the full **main.py** code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week4/ToDoAppWeek4/tasks.py)

You can see the full **task_list.py** code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week4/ToDoAppWeek4/task_list.py)

You can see the full **tasks.py** code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week4/ToDoAppWeek4/main.py)

You can see the full **doc.py** code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week4/ToDoAppWeek4/doc.py)