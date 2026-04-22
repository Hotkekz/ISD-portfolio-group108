# WEEK6 

# DEBUGGING, PROPERTIES and PERSISTENCE IN PYTHON

Learning Objective

By the end of this module, we will be able to:

- Understand and apply basic debugging techniques in Python.

- Use the property feature in Python to manage class attributes.

- Implement persistence using the DAO (Data Access Object) pattern with CSV and Pickle.

- Follow Object-Oriented Programming (OOP) principles when building applications.


## **1. Debugging**
Debugging is the `process` of `finding` and `fixing` `errors` (bugs) in your code.

- Unlike `syntax errors`, which stop your program from running, `logical errors` are more difficult to spot because your code runs but gives the wrong output.

- To help with this, we use a `debugger` instead of many print() statements.

A `debugger` lets you:

- Step through your code line by line

- Inspect variable values at each step

- Pause and resume the program to find exactly where things go wrong

Read more about debugging [here](https://aws.amazon.com/what-is/debugging/)

<br>

**Task:** Use the debugger in VSCode to debug a simple Python program. The [lab_week_6_debugging.pyfile](./lab_week_6_debugging.py) contains a simple Python program that has a bug (error) in it. This error is not a syntax error, but a logical error. The program runs, but it does not produce the correct output. Those errors are the most difficult to find and fix and a debugger can help you with this. 

## **Exercise 1: Finding the Problem**

**lab_week_6_debugging.pyfile**

```python
class Car:

    def __init__(self, speed:str=0) -> None:
        self.speed = speed
        self.odometer = 0
        self.time = 0

    def accelerate(self) -> None:
        self.speed += 5

    def brake(self):
        self.speed -= 5

    def step(self)  -> None:
        self.odometer += self.speed
        self.time += 1

    def average_speed(self) -> float:
        return self.odometer / self.time


if __name__ == '__main__':

    my_car = Car()
    print("I'm a car!")
    while True:
        action = input("What should I do? [A]ccelerate, [B]rake, "
                        "show [O]dometer, or show average [S]peed?").upper()
        if action not in "ABOS" or len(action) != 1:
            print("I don't know how to do that")
            continue
        if action == 'A':
            my_car.accelerate()
            print("Accelerating...")
        elif action == 'B':
            my_car.brake()
            print("Braking...")
        elif action == 'O':
            print("The car has driven {} kilometers".format(my_car.odometer))
        elif action == 'S':
            print("The car's average speed was {} kph".format(my_car.average_speed()))
        my_car.step()
```

Output:

```console
I'm a car!
What should I do? [A]ccelerate, [B]rake, show [O]dometer, or show average [S]peed?A
Accelerating...
What should I do? [A]ccelerate, [B]rake, show [O]dometer, or show average [S]peed?B
Braking...
What should I do? [A]ccelerate, [B]rake, show [O]dometer, or show average [S]peed?O
The car has driven 0 kilometers
What should I do? [A]ccelerate, [B]rake, show [O]dometer, or show average [S]peed?S
The car's average speed was 0 kph
What should I do? [A]ccelerate, [B]rake, show [O]dometer, or show average [S]peed?

```

The output tells us that the car has travelled 0 kilometres, even after pressing the accelerator once. This is unexpected because the car should have covered some distance


Let’s Debug the Code
To find out why the car reads 0 kilometers, use the debugger and look closely at what the program is doing step-by-step.

A `breakpoint` tells the debugger to pause the program just before executing a specific line of code. This checks the current state of the program — including variable values, call stack, and more.

### **Step to Set a Breakpoint**

1. Open the file in VSCode.

2. Find the line where the car's odometer is updated — this is line 15: Click on the area before the line number

```python
self.odometer += self.speed
```

3. Move your mouse pointer to the left side of the line number in the editor.

4. Click that space — a red dot will appear. This means a breakpoint is set.

<br>

5. After setting your breakpoint (red dot), look at the top right corner of the VSCode window.

6. You will see a green triangle (▶️) button, which is the run button.

7. Next to the green triangle, there is a small down arrow — click on it.

8. From the dropdown menu, select “Python: Debug File”.

<br>

![python debug image](./images/diagram1.png)


<br>

1. This will start the debugger and run your script in debug mode.

2.  The program will pause execution at your breakpoint, allowing you to inspect variables and program state.

3.  Press A and then Enter to accelerate the car. This will run the script and pause at the breakpoint you set.
4.  

<br>

![diagram](./images/diagram2.png)

<br>

13. On the left side of the screen (unless you have moved it), you will see the Variables panel. This shows all the variables currently in scope, including both local and global variables.

14. Find and expand the variable called self. This represents the car object. Inside self, you will see its attributes:

- odometer is set to 0

- speed is set to 5

- time is set to 0

![diagram3](./images/diagram3.JPG)


15. Press the Step Over button in the VS Code window: 

<br>

![diagram4](./images/diagram4.JPG)

<br>


## **2. Properties using the @property decorator**
In Python, `@property` is a `built-in decorator` that allows a method to be accessed `like an attribute`.

It is useful when:

- A value needs to be `calculated` or `processed`

- But should still look like a simple variable when accessed

Normally, methods are called with parentheses:

```python
car.get_speed()
```
But with `@property`, a method can be used like this:

```python
car.speed
```
The method can be used without the `()`.

<br>

**RECAP:** Refer back to the ToDO App Codes.


As `tasks` are added over time in the ToDo application, the `tasks` attribute of the `TaskList` class will contain both completed and uncompleted tasks.

In order to view only the uncompleted tasks, a method can be created to filter them:

```python
class TaskList:
# ....
    def uncompleted_tasks(self) -> list[Task]:
        return [task for task in self.tasks if not task.completed]

```

This method returns a list of tasks that are not marked as completed. 

It uses `list comprehension`, a concise way to loop through a list and apply a condition or transformation.
More about list comprehension can be found here: (https://www.w3schools.com/python/python_lists_comprehension.asp)


Instead of calling the method with `task_list.uncompleted_tasks()`, it is possible to use a property so the same result is accessed more naturally:



```python
class TaskList:
    # ...
    @property
    def uncompleted_tasks(self) -> list[Task]:
        return [task for task in self.tasks if not task.completed]

```

With this change, accessing the list of uncompleted tasks becomes as simple as referencing `task_list.uncompleted_tasks`.

<br>

**Task:** Modify the view_tasks method of the TaskList class to only show the uncompleted tasks using
the new property. Change the text that is printed to something along the lines of "The following tasks are
still to be done:" so that users know that they are looking at the uncompleted tasks. Ensure that you show
the right indices by removing the “enumerate” statement and using the index() method to get the index
for printing out the task info in the format: print(f"{ix}: {task}"). This is important as you are
now using the uncompleted_tasks property and are hiding the completed tasks.
Then, test whether everything still works as expected by running the main.py file. You should see that
only the uncompleted tasks are shown when you view the tasks.

### **Updated UML Diagram**

![diagram6](./images/diagram6.png)

<br>

### Modified `view_tasks()` Method

```python
def view_tasks(self) -> None:
    """
    Displays only the uncompleted tasks from the task list.
    Shows a message if there are no uncompleted tasks.
    """
    if not self.uncompleted_tasks:
        print("No uncompleted tasks found.")
    else:
        print("The following tasks are still to be done:")
        for task in self.uncompleted_tasks:
            ix = self.tasks.index(task)  # Get original index in full list
            print(f"{ix}: {task}")       # Show index and task info
        print(f"Uncompleted Tasks: {len(self.uncompleted_tasks)}")

```

Output:

```console
Enter your name: group 24
Enter your email: group24@student.uws.ac.uk

Welcome Group 24! Your email is group24@student.uws.ac.uk  
Task 'Go to the gym' added successfully on 2025-06-08 19:31.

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
Select your option (1-9): 2
The following tasks are still to be done:
0: Go to the gym (Recurring) | Due: 2025-07-06 | Interval: 
7 days | Completed on: ['2025-06-29', '2025-06-22', '2025-06-14']
Uncompleted Tasks: 1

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
Select your option (1-9):
```


<br>


## **3. Implementing Persistence**

Right now, the ToDo app `does not remember tasks` after it's closed. Every time the app runs, all task data is lost.

To fix this, `persistence` needs to be added.

<br>

`Persistence` means saving the program’s state (like tasks created or completed) so it can be loaded again later.

### We can implement it in few steps

1. Decide on a format in which to save the tasks. For this exercise, we are going to use a `CSV` file. 
   
2. `CSV` is easy to read and write.

3. It works well for tabular data.

4. It does not require special software — can be opened with Excel or Notepad.

5. Each row is a task.

6. Each value (title, due date, completed status) is separated by a comma.

<br>

Once this is implemented, the app will remember tasks — making it a real-world, usable tool.

<br>

### Updated UML Diagram

![diagram7](./images/diagram7.png)

<br>

The `uncompleted_tasks` function in the `TaskList` class is defined using the `@property` decorator.
This means it behaves like an attribute, not a regular method, and is accessed as `task_list.uncompleted_tasks `(without parentheses).
Therefore, in the UML diagram, it is placed in the `attributes section`, not the method section. This visually emphasizes that it behaves like a data field, even though it performs computation internally.

The `main()` function acts as the `entry point` of the application. It handles user input and coordinates the flow of the program by interacting with:

`TaskList` (to manage tasks),

`TaskDAO` or `TaskTestDAO` (to persist or load tasks),

and the individual `Task` or `RecurringTask` instances.

<br>
<br>

## Exercise 1: DAO

To make sure the ToDo app does not lose the task list after it is closed, a method for storing the tasks is needed. This is known as **persistence**. A common and easy format for saving such data is a **CSV file** (Comma-Separated Values), where each line contains task information separated by commas.

Instead of mixing file saving code into the task-handling part of the program, it is better to separate that logic using a design approach known as the `DAO pattern`.

DAO stands for `Data Access Object`. It helps split the code that handles saving and loading (data) from the code that manages tasks and user input (logic). With this, changes to how data is stored later (like switching from CSV to database) won’t affect the rest of the program. More information on the DAO pattern here(
https://www.digitalocean.com/community/tutorials/dao-design-pattern)

Here, a class like `TaskDAO` can be created. This class will handle reading from and writing to a CSV file. It keeps the main program cleaner and makes the task list easier to test and manage.

Also, instead of filling the task list in `main()` with sample data directly, that job can be moved into the DAO. This gives the impression that the tasks were already stored and are just being loaded.


Create a new module called `dao`. Within the module, create a `TaskTestDAO` class

```python

class TaskTestDAO:
    def __init__(self, storage_path: str) -> None:
        self.storage_path = storage_path
    
    def get_all_tasks(self) -> list[Task]:
        task_list =[
            Task("Buy groceries", datetime.now() - timedelta(days=4)),
            Task("Do laundry", datetime.now() - timedelta(days=-2)),
            Task("Clean room", datetime.now() + timedelta(days=-1)),
            Task("Do homework", datetime.now() + timedelta(days=3)),
            Task("Walk dog", datetime.now() + timedelta(days=5)),
            Task("Do dishes", datetime.now() + timedelta(days=6))
        
        ]

        # sample recurring task
        r_task = RecurringTask("Go to the gym", datetime.now(),
        timedelta(days=7))
        # propagate the recurring task with some completed dates
        r_task.completed_dates.append(datetime.now() - timedelta(days=7))
        r_task.completed_dates.append(datetime.now() - timedelta(days=14))
        r_task.completed_dates.append(datetime.now() - timedelta(days=22))
        r_task.date_created = datetime.now() - timedelta(days=28)

        task_list.append(r_task)
        return task_list

    def save_all_tasks(self, tasks: list[Task]) -> None:
        pass

```

---

<br>

**Task**: Modify the ToDo app to use the `TaskTestDAO` class to create the task list rather than doing it within
the `propagate_task_list` method of the main module.
To achieve this:
 - remove the `propagate_task_list` function from the main module
 - change the main function to remove the call to the `propagate_task_list` function
 - add two new choices to the main function: one to load the tasks from the DAO and one to save the
tasks to the DAO.
 - when the user uses one of these choices, ask them for a file path and then create an instance of the
`TaskTestDAO` class using this file path. Then, use the appropriate method to load/save the tasks. (Note:
when loading the tasks, you may need to use a loop to add the tasks to the task list one by one.)
Then, run the app and view all tasks. If you have done it correctly, you should see (before loading the
tasks) that the task list is empty. Then, when you load the tasks, you should see the sample tasks that we
have created in the `TaskTestDAO` class. 


### Updated `main.py` file

```python
from task_list import TaskList 
from users import Owner
from tasks import Task, RecurringTask
from datetime import timedelta, datetime
from dao import TaskTestDAO  # ← Import your DAO class

def main() -> None:
    """Runs the main program loop."""

    # Ask user info for owner
    owner_name = input("Enter your name: ").capitalize()
    owner_email = input("Enter your email: ")
    owner = Owner(owner_name, owner_email)
    print(f"\nWelcome {owner.name}! Your email is {owner.email}")

    # Create empty task list
    task_list = TaskList(owner)

    while True:
        # Show menu
        print(f"\n To-Do List Menu - {task_list.owner.name}")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Mark Task As Completed")
        print("5. Change Task Title")
        print("6. Change Task Due Date")
        print("7. Change Task Description")
        print("8. View Overdue Tasks")
        print("9. Load Tasks from DAO")
        print("10. Save Tasks to DAO")
        print("11. Exit")

        choice = input("Select your option (1-11): ")

        if choice == "1":
            task_type = input("Do you want to add a normal task or recurring task? (normal/recurring): ").strip().lower()
            title = input("Enter a task title: ")
            desc = input("Task description: ")
            try:
                due_date_input = input("Due date (YYYY-MM-DD): ")
                due_date = datetime.strptime(due_date_input, "%Y-%m-%d")

                if task_type == "recurring":
                    interval_days = int(input("Enter interval in days (e.g., 7 for weekly): "))
                    interval = timedelta(days=interval_days)
                    task = RecurringTask(title, due_date, interval)
                    task_list.add_task_object(task)
                else:
                    task_list.add_task(title, desc, due_date)
            except ValueError:
                print("Invalid date or interval.")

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
            task_list.change_description()

        elif choice == "8":
            task_list.view_overdue_tasks()

        elif choice == "9":
            file_path = input("Enter file path to load tasks from: ")
            dao = TaskTestDAO(file_path)
            loaded_tasks = dao.get_all_tasks()
            for task in loaded_tasks:
                task_list.add_task_object(task)
            print("Tasks loaded successfully.")

        elif choice == "10":
            file_path = input("Enter file path to save tasks to: ")
            dao = TaskTestDAO(file_path)
            dao.save_all_tasks(task_list.tasks)
            print("Tasks saved (dummy action in test DAO).")

        elif choice == "11":
            task_list.confirm_exit()

        else:
            print("Invalid option. Please try again.")


# Run the main function only if this file is executed directly
if __name__ == "__main__":
    main()

```

<br>

**Note:** The `TaskTestDAO` class only provides methods to `load` (get) and `save` (write) all tasks at once. This is enough for a simple version of the app and helps demonstrate how data can be saved and reloaded.

However, in real-world applications where:

- There are many tasks,

- Or multiple users accessing the same data at once,

…it is more efficient to include methods that can:

- Load a `single task`,

- Update a `specific task`,

- Or delete `just one task`,

instead of reading or saving the entire file every time.

For now, the DAO is used simply as an `import`/`export` tool for saving and loading the entire task list.

<br>

## Exercise 2: CSV Persistence
After implementing `DAO`, we will proceed to implement `persistent` using a CSV file. 

Create a file `tasks.csv`. It contains the same tasks that is hard-coded into TaskTestDAO class`.

Sample of the `tasks.csv` can be seen [here](/ToDoAppWeek6/tasks.csv)

Open the file (in Excel or even in VSCode) and see how the data is stored. You will see that each line
represents a task and that the values are separated by a comma.
We are now going to add functionality that allows us to read the tasks from this file, create the respective
Task objects and add them to the `TaskList`. Additionally, we are going to add functionality that allows
us to save the tasks to this file as well.

This aligns with the concept of `Serialization`. 

**`Serialization`** is the process of converting an object into a stream of bytes to store the object or transmit it to memory, a database, or a file. The main purpose of
serializing an object is to be able to recreate it when needed. Here, we are going to serialize the
tasks to a CSV file. There may be better formats out there (see the extra, optional task at the end of this
lab) but the CSV format is simple and easy to understand and serves well for the purpose of this exercise

**Updated DAO Module

```python
import task.csv

class TaskCsvDAO:
    def __init__(self, storage_path: str) -> None:
        self.storage_path = storage_path

        self.fieldnames = ["title", "type", "date_due", "completed", "interval", "completed_dates", "date_created"]
    
    def get_all_tasks(self) -> list[Task]:
        task_list = []
        with open(self.storage_path, "r") as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                task_type = row["type"]
                task_title = row["title"]
                task_date_due = row["date_due"]
                task_completed = row["completed"]
                task_interval = row["interval"]
                task_date_created = row["date_created"]
                task_completed_dates = row["completed_dates"]
                
                task_list.append(task)
            return task_list

    def save_all_tasks(self, tasks: list[Task]) -> None:
        
        with open(self.storage_path, "w", newline='') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames)
            writer.writeheader()
            for task in tasks:
                row = {}
                

                row["title"] = None
                row["type"] = None
                row["date_due"] = None
                row["completed"] = None
                row["interval"] = None
                row["completed_dates"] = None
                row["date_created"] = None


                writer.writerow(row)

```

<br>

---

### Summary of the dao.py module above 

The code might show some warning lines for now — these will be fixed soon. A new part of the code is the `fieldnames` list, which holds the column names used in the CSV file. These match the attributes in the `Task` and `RecurringTask` classes.

There are two main methods: `get_all_tasks`, which reads tasks from the CSV file and creates the task objects, and `save_all_tasks`, which saves current tasks to the file.

The `open()` function is used to access the file. `"r"` is for reading, and `"w"` is for writing. The `newline=''` helps keep the file format correct on all systems. You can learn more about `open()` here: [W3Schools - open()](https://www.w3schools.com/python/python_file_open.asp)

The code uses the `csv` module’s `DictReader` and `DictWriter` to read and write rows as dictionaries. These help match each piece of task data with the correct column name. The `get_all_tasks` method loops through each line in the file and pulls out the needed values.

<br>
<br>

**Task A**: Complete the ``get_all_tasks`` method to read the tasks from the CSV file and create the
respective task objects. For this, you should:
- Change the main module to use the `TaskCsvDAO` class (rather than the `TaskTestDAO` class) to create
the task list when importing the tasks
- Use the debugger to step through the code and look at the variable values and how the data is read from
the file
- Create a new `Task` or `RecurringTask` object for each row in the file and add it to the task_list.
Here you should build a conditional that checks the type and acts accordingly.
- Ensure you handle the variable types correctly. You can parse the dates using the
`datetime.datetime.strptime(DATE_VAR, "%Y-%m-%d")` method, which returns a `datetime`
`object` (similar to what we have done before). Do not forget that the `completed_dates` attribute is a
list of dates, which should be parsed as well (Hint: you can use the `str.split` method to split a string
into a list of strings and then use a loop to parse each string into a `datetime` object). Additionally,ensure
that when parsing the interval you only select the first number in the stored string (**Hint:** use the `.split()`
method). 

If completed successfully, we should see that the tasks are loaded from the CSV file and added to the task list when you run the main.py file

<br>

### Updated UML Diagram

![diagram8](./images/diagram8.png)

**Note:** `TaskCsvDAO` class replaced  `TaskTestDAO` class

<br>

### Updated dao.py

```python
from tasks import Task, RecurringTask
import csv
from datetime import datetime, timedelta

class TaskCsvDAO:
    def __init__(self, storage_path: str) -> None:
        self.storage_path = storage_path
        self.fieldnames = ["title", "type", "date_due", "completed", "interval", "completed_dates", "date_created"]

    def get_all_tasks(self) -> list[Task]:
        task_list = []
        with open(self.storage_path, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                task_type = row["type"]
                title = row["title"]
                date_due = datetime.strptime(row["date_due"], "%Y-%m-%d")
                completed = row["completed"].lower() == "true"
                date_created = datetime.strptime(row["date_created"], "%Y-%m-%d")

                if task_type == "recurring":
                    interval_days = int(row["interval"].split()[0])
                    interval = timedelta(days=interval_days)
                    task = RecurringTask(title, date_due, interval)
                    task.date_created = date_created
                    task.completed = completed
                    completed_dates_str = row["completed_dates"]
                    if completed_dates_str:
                        for date_str in completed_dates_str.split(";"):
                            task.completed_dates.append(datetime.strptime(date_str, "%Y-%m-%d"))
                else:
                    task = Task(title, date_due)
                    task.date_created = date_created
                    task.completed = completed

                task_list.append(task)

        return task_list

    def save_all_tasks(self, tasks: list[Task]) -> None:
        with open(self.storage_path, "w", newline='') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames)
            writer.writeheader()
            for task in tasks:
                row = {
                    "title": task.title,
                    "type": "recurring" if isinstance(task, RecurringTask) else "normal",
                    "date_due": task.due_date.strftime("%Y-%m-%d"),
                    "completed": str(task.completed),
                    "interval": f"{task.interval.days} days" if isinstance(task, RecurringTask) else "",
                    "completed_dates": ";".join([d.strftime("%Y-%m-%d") for d in task.completed_dates]) if isinstance(task, RecurringTask) else "",
                    "date_created": task.date_created.strftime("%Y-%m-%d")
                }
                writer.writerow(row)

```

<br>

### Updated main.py

```python
from task_list import TaskList 
from users import Owner
from tasks import Task, RecurringTask
from datetime import timedelta, datetime
from dao import TaskCsvDAO  

def main() -> None:
    """Runs the main program loop."""

    # Ask user info for owner
    owner_name = input("Enter your name: ").capitalize()
    owner_email = input("Enter your email: ")
    owner = Owner(owner_name, owner_email)
    print(f"\nWelcome {owner.name}! Your email is {owner.email}")

    # Create empty task list
    task_list = TaskList(owner)

    while True:
        # Show menu
        print(f"\n To-Do List Menu - {task_list.owner.name}")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Mark Task As Completed")
        print("5. Change Task Title")
        print("6. Change Task Due Date")
        print("7. Change Task Description")
        print("8. View Overdue Tasks")
        print("9. Load Tasks from DAO")
        print("10. Save Tasks to DAO")
        print("11. Exit")

        choice = input("Select your option (1-11): ")

        if choice == "1":
            task_type = input("Do you want to add a normal task or recurring task? (normal/recurring): ").strip().lower()
            title = input("Enter a task title: ")
            desc = input("Task description: ")
            try:
                due_date_input = input("Due date (YYYY-MM-DD): ")
                due_date = datetime.strptime(due_date_input, "%Y-%m-%d")

                if task_type == "recurring":
                    interval_days = int(input("Enter interval in days (e.g., 7 for weekly): "))
                    interval = timedelta(days=interval_days)
                    task = RecurringTask(title, due_date, interval)
                    task_list.add_task_object(task)
                else:
                    task_list.add_task(title, desc, due_date)
            except ValueError:
                print("Invalid date or interval.")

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
            task_list.change_description()

        elif choice == "8":
            task_list.view_overdue_tasks()

        elif choice == "9":
            file_path = input("Enter file path to load tasks from: ")
            dao = TaskCsvDAO(file_path)
            loaded_tasks = dao.get_all_tasks()
            for task in loaded_tasks:
                task_list.add_task_object(task)
            print("Tasks loaded successfully.")

        elif choice == "10":
            file_path = input("Enter file path to save tasks to: ")
            dao = TaskCsvDAO(file_path)
            dao.save_all_tasks(task_list.tasks)
            print("Tasks saved (dummy action in test DAO).")

        elif choice == "11":
            task_list.confirm_exit()

        else:
            print("Invalid option. Please try again.")


# Run the main function only if this file is executed directly
if __name__ == "__main__":
    main()


```

<br>

### Output:

```console
Enter your name: group 24
Enter your email: group24@student.uws.ac.uk

Welcome Group 24! Your email is group24@student.uws.ac.uk

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11): 2
No uncompleted tasks found.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11): 9
Enter file path to load tasks from: tasks.csv
Task 'Buy groceries' added successfully on 2024-03-07 00:00.
Task 'Do laundry' added successfully on 2024-03-07 00:00.  
Task 'Clean room' added successfully on 2024-03-07 00:00.  
Task 'Do homework' added successfully on 2024-03-07 00:00. 
Task 'Walk dog' added successfully on 2024-03-07 00:00.    
Task 'Do dishes' added successfully on 2024-03-07 00:00.   
Task 'Go to the gym' added successfully on 2024-02-08 00:00.
Tasks loaded successfully.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11): 2
The following tasks are still to be done:
0: Task: Buy groceries | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-03
1: Task: Do laundry | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-09
2: Task: Clean room | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-06
3: Task: Do homework | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-10
4: Task: Walk dog | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-12
5: Task: Do dishes | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-13
6: Task: Go to the gym | Description:  | Completed: No | Created on: 2024-02-08 | Due: 2024-03-07
Uncompleted Tasks: 7

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11):

```

<br>

**Task B:** Complete the `save_all_tasks` method to write the tasks to the CSV file. For this, you should:
- Change the main module to use the `TaskCsvDAO `class to save the tasks to the file when the user selects
the save option
- Replace the None values in this method with the correct values from the task object. You should use the
`datetime.datetime.strftime(DATE_VAR, "%Y-%m-%d")` method to convert the `datetime` objects to strings and also use the `str.join` method to join the list of completed dates into a single string that is separated by a comma.
- Store the type of the task as a string in the CSV file by using a conditional with the `isinstance` method.
If the task is an instance of the RecurringTask class, store "RecurringTask" in the type column. If it is
an instance of the Task class, store "Task" in the type column. (https://www.w3schools.com/python/ref_func_isinstance.asp ) Note that you can add lines of code as needed.

After you have completed this task, run the `main.py` file and save the tasks to the CSV file. If you think
it works, add a new task, and save the tasks again. Then open the CSV file and see whether the new task
has been added to the file. If it has, you have successfully implemented the persistence using a CSV file.
If you encounter any problems, use the debugger to step through the code and see what is happening at
each step. Most of the time there will be a simple mistake such as incorrect variable types which you can
easily fix. Otherwise, please speak to your lab tutor. 

<br>

`task.csv` file before accepting new inputs 

```python
title,type,date_due,completed,interval,completed_dates,date_created
Buy groceries,Task,2024-03-03,False,,,2024-03-07
Do laundry,Task,2024-03-09,False,,,2024-03-07
Clean room,Task,2024-03-06,False,,,2024-03-07
Do homework,Task,2024-03-10,False,,,2024-03-07
Walk dog,Task,2024-03-12,False,,,2024-03-07
Do dishes,Task,2024-03-13,False,,,2024-03-07
Go to the gym,Task,2024-03-07,False,,,2024-02-08

```

<br>

Update the `save_all_tasks()` method in `dao.py`

```python
def save_all_tasks(self, tasks: list[Task]) -> None:
        """
        Save all tasks to a CSV file.

        Args:
            tasks (list[Task]): List of task objects to be saved.
        """
        with open(self.storage_path, "w", newline='') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames)
            writer.writeheader()

            for task in tasks:
                row = {}
                row["title"] = task.title
                row["type"] = "RecurringTask" if isinstance(task, RecurringTask) else "Task"
                row["date_due"] = task.due_date.strftime("%Y-%m-%d")
                row["completed"] = task.completed
                row["date_created"] = task.date_created.strftime("%Y-%m-%d")

                if isinstance(task, RecurringTask):
                    row["interval"] = str(task.interval.days)
                    row["completed_dates"] = ",".join(
                        [dt.strftime("%Y-%m-%d") for dt in task.completed_dates]
                    )
                else:
                    row["interval"] = ""
                    row["completed_dates"] = ""

                writer.writerow(row)

```
<br>

Output

```console
Enter your name: group 24
Enter your email: group24@student.uws.ac.uk

Welcome Group 24! Your email is group24@student.uws.ac.uk

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11): 9
Enter file path to load tasks from: tasks.csv
Task 'Buy groceries' added successfully on 2024-03-07 00:00.
Task 'Do laundry' added successfully on 2024-03-07 00:00.
Task 'Clean room' added successfully on 2024-03-07 00:00.  
Task 'Do homework' added successfully on 2024-03-07 00:00. 
Task 'Walk dog' added successfully on 2024-03-07 00:00.    
Task 'Do dishes' added successfully on 2024-03-07 00:00.   
Task 'Go to the gym' added successfully on 2024-02-08 00:00.
Tasks loaded successfully.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11): 2
The following tasks are still to be done:
0: Task: Buy groceries | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-03
1: Task: Do laundry | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-09
2: Task: Clean room | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-06
3: Task: Do homework | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-10
4: Task: Walk dog | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-12
5: Task: Do dishes | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-13
6: Task: Go to the gym | Description:  | Completed: No | Created on: 2024-02-08 | Due: 2024-03-07
Uncompleted Tasks: 7

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11): 1
Do you want to add a normal task or recurring task? (normal/recurring): normal
Enter a task title: Submit assignment
Task description: OOP group assignment
Due date (YYYY-MM-DD): 2025-07-18
Task 'Submit assignment' added successfully on 2025-07-07 10:33.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11): 1
Do you want to add a normal task or recurring task? (normal/recurring): recurring
Enter a task title: Do assignment
Task description: Complete OOP's weekly group assessment
Due date (YYYY-MM-DD): 2025-05-24
Enter interval in days (e.g., 7 for weekly): 7
Task 'Do assignment' added successfully on 2025-07-07 10:35.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11): 10
Enter file path to save tasks to: tasks.csv
Tasks saved.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11): 2
The following tasks are still to be done:
0: Task: Buy groceries | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-03
1: Task: Do laundry | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-09
2: Task: Clean room | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-06
3: Task: Do homework | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-10
4: Task: Walk dog | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-12
5: Task: Do dishes | Description:  | Completed: No | Created on: 2024-03-07 | Due: 2024-03-13
6: Task: Go to the gym | Description:  | Completed: No | Created on: 2024-02-08 | Due: 2024-03-07
7: Task: Submit assignment | Description: OOP group assignment | Completed: No | Created on: 2025-07-07 | Due: 2025-07-18
8: Do assignment (Recurring) | Due: 2025-05-24 | Interval: 
7 days | Completed on: []
Uncompleted Tasks: 9

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Exit
Select your option (1-11):

```

The new tasks.csv file 

```console
title,type,date_due,completed,interval,completed_dates,date_created
Buy groceries,Task,2024-03-03,False,,,2024-03-07
Do laundry,Task,2024-03-09,False,,,2024-03-07
Clean room,Task,2024-03-06,False,,,2024-03-07
Do homework,Task,2024-03-10,False,,,2024-03-07
Walk dog,Task,2024-03-12,False,,,2024-03-07
Do dishes,Task,2024-03-13,False,,,2024-03-07
Go to the gym,Task,2024-03-07,False,,,2024-02-08
Submit assignment,Task,2025-07-18,False,,,2025-07-07
Do assignment,RecurringTask,2025-05-24,False,7,,2025-07-07

```

<br>

## Optional Exercise 3: Serialization using Pickle

Implement serialization of the tasks using the pickle module. This is a module that allows you to serialize and deserialize Python objects (without needing to handle the
attributes of the object individually). As you may see, this is much easier to use than the csv module,
especially when you have complex objects and start changing the structure of the object as your codebase
grows.


Have a look at how to use pickle here: https://wiki.python.org/moin/UsingPickle

Then, implement a new DAO called TaskPickleDAO that uses the pickle module to save and load the tasks to/from a file. Use the same method names but change the implementation to use the pickle module to save the full list of task objects to a file and load them from a file.


<br>

### UML Diagram

![diagram9](./images/diagram9.png)

<br>


### <ins>Step 1</ins>: Add `TaskPickleDAO` class to `dao.py `

```python
import pickle

class TaskPickleDAO:
    def __init__(self, storage_path: str) -> None:
        """
        Initialize DAO with the path to the pickle file.
        """
        self.storage_path = storage_path

    def save_all_tasks(self, tasks: list[Task]) -> None:
        """
        Serialize and save the list of Task objects to a pickle file.
        """
        try:
            with open(self.storage_path, "wb") as file:
                pickle.dump(tasks, file)
        except Exception as e:
            print(f"Error saving tasks: {e}")

    def get_all_tasks(self) -> list[Task]:
        """
        Load and deserialize the list of Task objects from the pickle file.
        Returns an empty list if file not found or error occurs.
        """
        try:
            with open(self.storage_path, "rb") as file:
                tasks = pickle.load(file)
                return tasks
        except FileNotFoundError:
            print("Pickle file not found. Returning empty task list.")
            return []
        except Exception as e:
            print(f"Error loading tasks: {e}")
            return []

```

<br>

### <ins>Step 2: </ins>Update `main.py` menu and options to allow choosing Pickle-based loading/saving:

<br>

```python
print("11. Load Tasks from Pickle File")
print("12. Save Tasks to Pickle File")

```

<br>

Add the corresponding logic

```python
elif choice == "11":
    file_path = input("Enter Pickle file path to load tasks from: ")
    dao = TaskPickleDAO(file_path)
    loaded_tasks = dao.get_all_tasks()
    for task in loaded_tasks:
        task_list.add_task_object(task)
    print("Tasks loaded from Pickle.")

elif choice == "12":
    file_path = input("Enter Pickle file path to save tasks to: ")
    dao = TaskPickleDAO(file_path)
    dao.save_all_tasks(task_list.tasks)
    print("Tasks saved to Pickle file.")

```

<br>

**NOTE:** `tasks.pkl` do `not` need to be manually created . The file is `automatically` created when option 12 is selected and a valid path is provided like `tasks.pkl`.

Just make sure:

- At least one task is added

- A proper file name ending in .pkl is entered



<br>

### Sample Output

```console
Enter your name: group 24
Enter your email: group24@student.uws.ac.uk

Welcome Group 24! Your email is group24@student.uws.ac.uk

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Load Tasks from Pickle File
12. Save Tasks to Pickle File
13. Exit
Select your option (1-13): 1
Do you want to add a normal task or recurring task? (normal/recurring): normal
Enter a task title: Submit Assignment
Task description: Submit OOP Assignment
Due date (YYYY-MM-DD): 2025-07-25
Task 'Submit Assignment' added successfully on 2025-07-10 20:22.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Load Tasks from Pickle File
12. Save Tasks to Pickle File
13. Exit
Select your option (1-13): 2
The following tasks are still to be done:
0: Task: Submit Assignment | Description: Submit OOP Assignment | Completed: No | Created on: 2025-07-10 | Due: 2025-07-25
Uncompleted Tasks: 1

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Load Tasks from Pickle File
12. Save Tasks to Pickle File
13. Exit
Select your option (1-13): 12
Enter Pickle file path to save tasks to: tasks.pkl
Tasks saved to Pickle file.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Load Tasks from Pickle File
12. Save Tasks to Pickle File
13. Exit
Select your option (1-13): 11
Enter Pickle file path to load tasks from: tasks.pkl
Task 'Submit Assignment' added successfully on 2025-07-10 20:22.
Tasks loaded from Pickle.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Load Tasks from DAO
10. Save Tasks to DAO
11. Load Tasks from Pickle File
12. Save Tasks to Pickle File
13. Exit
Select your option (1-13):
```

---

<br>


## Conclusion

This module introduced three important topics that help make Python programs better: debugging, properties, and saving data.

Debugging is the process of finding and fixing mistakes in a program. Some mistakes are easy to see, but others are harder because the program runs but gives the wrong result. These are called logical errors. Using a debugger helps by letting you go through the code step by step and check what each part is doing.

Properties were also covered. In Python, a property lets you use a method like a regular variable. This is useful when a value needs to be calculated or updated automatically, but you still want the code to look simple and easy to read.

The module also explained how to save data using the DAO (Data Access Object) pattern. This lets the program store tasks in a file and load them later, even after the program has been closed. CSV and Pickle files were used to keep the data safe and reusable.

These tools and techniques were added to the to-do list program, making it more complete and useful. The program can now save tasks, load them again, and handle both normal and recurring tasks. These skills are important for building programs that are easy to use, fix, and improve over time.


<br>

---

<br>

You can see the full main.py code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week6/ToDoAppWeek6/main.py)

You can see the full task_list.py code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week6/ToDoAppWeek6/task_list.py)

You can see the full tasks.py code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week6/ToDoAppWeek6/tasks.py)


You can see the full users.py code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week6/ToDoAppWeek6/users.py)

You can see the full dao.py code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week6/ToDoAppWeek6/dao.py)


You can see the full documentation of the codes in doc.py code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week6/ToDoAppWeek6/doc.py)