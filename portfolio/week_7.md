# Week 7

# Writing Better Python Code with SOLID Principles and Exception Handling

## Overview

This week focuses on applying key software design principles known as `SOLID` along with the fundamentals of `exception handling` in Python. The goal is to improve the maintainability, flexibility, and robustness of the ToDoApp developed in previous tasks.

By completing the exercises, we will:

* Understand the SOLID principles and how they relate to object-oriented programming.
* Identify and resolve violations of good design practices.
* Implement exception handling to build error-resilient applications.
* Begin to separate user interface from business logic to promote better structure.

---

## 1. SOLID Principles

The SOLID principle is one of the commonly used set of principles that helps in writing better Object Oriented code.

<br>

### Exercise 1: S - Single Responsibility Principle (SRP)

Each class should focus on one clearly defined responsibility. This ensures better modularity and makes the code easier to manage.

In the previous version of the ToDoApp, each class has its own responsibility:

* `Task` and `RecurringTask` represent task data.
* `TaskList` handles task collection and management.
* DAO classes (`TaskCsvDAO`, `TaskPickleDAO`, `TaskTestDAO`) take care of persistence.

However, the main module `main.py` combines several concerns: it presents the menu, handles input, and coordinates logic. This violates SRP. Separating the UI logic into its own class/module will improve maintainability and testability.

> Reference Examples:
>
> * [https://github.com/heykarimoff/solid.python/blob/master/1.srp.py](https://github.com/heykarimoff/solid.python/blob/master/1.srp.py)
> * [https://github.com/gicornachini/SOLID/tree/master/SRP](https://github.com/gicornachini/SOLID/tree/master/SRP)

---

### Exercise 2: O - Open/Closed Principle (OCP)

Code should be open for extension but closed for modification. New features should be added without altering existing functionality.

This is already applied in the ToDoApp. The `RecurringTask` class extends `Task` to add recurrence behavior, without changing the `Task` class.

If a new type such as `HighPriorityTask` is required, a new subclass can be created based on `Task`. Similarly, DAO classes can be extended by introducing a shared interface.

> Reference Examples:
>
> * [https://github.com/heykarimoff/solid.python/blob/master/2.ocp.py](https://github.com/heykarimoff/solid.python/blob/master/2.ocp.py)
> * [https://github.com/gicornachini/SOLID/tree/master/OCP](https://github.com/gicornachini/SOLID/tree/master/OCP)

---

### Exercise 3: L - Liskov Substitution Principle (LSP)

Subtypes should be replaceable for their base types without altering program correctness.

`RecurringTask` inherits from `Task` and behaves as a compatible substitute. It overrides the completion behavior but still supports the interface and expectations of `Task`, maintaining program stability.

> Reference Examples:
>
> * [https://github.com/heykarimoff/solid.python/blob/master/3.lsp.py](https://github.com/heykarimoff/solid.python/blob/master/3.lsp.py)
> * [https://github.com/gicornachini/SOLID/tree/master/LSP](https://github.com/gicornachini/SOLID/tree/master/LSP)

---

### Exercise 4: I - Interface Segregation Principle (ISP)

Clients should not be forced to depend on interfaces they do not use. Smaller, role-specific interfaces help avoid unnecessary dependencies.

Python does not have strict interfaces, but classes in the ToDoApp have focused responsibilities. The `Task` and `RecurringTask` classes provide only relevant methods for managing tasks. A violation would be including a method irrelevant to one subclass.

> Reference Examples:
>
> * [https://github.com/heykarimoff/solid.python/blob/master/4.isp.py](https://github.com/heykarimoff/solid.python/blob/master/4.isp.py)
> * [https://github.com/gicornachini/SOLID/tree/master/ISP](https://github.com/gicornachini/SOLID/tree/master/ISP)

---

### Exercise 5: D - Dependency Inversion Principle (DIP)

High-level modules should rely on abstractions, not concrete implementations. This helps reduce coupling and supports flexibility.

In the ToDoApp, `TaskList` interacts with task objects via the `Task` abstraction. It does not need to know whether the task is recurring or not. Likewise, `TaskList` does not access storage directly. DAO classes abstract away the file handling, allowing storage logic to evolve without altering the business logic.

> Reference Examples:
>
> * [https://github.com/heykarimoff/solid.python/blob/master/5.dip.py](https://github.com/heykarimoff/solid.python/blob/master/5.dip.py)
> * [https://github.com/gicornachini/SOLID/tree/master/DIP](https://github.com/gicornachini/SOLID/tree/master/DIP)

---

## 2) Exception Handling (Optional)

Some runtime errors—such as invalid input or missing files—cannot be prevented in advance. Exception handling provides a structured way to deal with such cases without crashing the application.

### Key Concepts

* `try`: Run the code block and monitor for exceptions.
* `except`: Define recovery or response actions.
* `else`: Execute only if no exceptions occur.
* `finally`: Always run, useful for cleanup.

> Tutorials:
>
> * [https://docs.python.org/3/tutorial/errors.html](https://docs.python.org/3/tutorial/errors.html)
> * [https://www.w3schools.com/python/python\_try\_except.asp](https://www.w3schools.com/python/python_try_except.asp)



**Task:** Modify the main module to handle errors that occur when users try to do something with a task
that does not exist (everywhere where the ``get_task`` method is called). For this, you should:
- use a `try-except` block to catch the `IndexError` that is raised when the user enters an index that
does not exist.
- print a message to the user that the index does not exist and ask them to try again.
- Note: you may violate the DRY principle here. We obtain and handle the same error in multiple places.
We will fix this later in the lab, just keep it in mind for now.
If you now run the `main.py` file and try to do something with a task that does not exist, you should see
that the program does not crash and that you are prompted to try again.

<br>

![Diagram 2](./Images/diagram2.png)

<br>

**Updated `main.py` file**

```python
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
    print("11. Load Tasks from Pickle File")
    print("12. Save Tasks to Pickle File")
    print("13. Exit")

    choice = input("Select your option (1-13): ")

    if choice == "1":
        while True:
            task_type = input("Do you want to add a normal task or recurring task? (normal/recurring): ").strip().lower()
            if task_type in ["normal", "recurring"]:
                break
            else:
                print("Invalid choice. Please enter either 'normal' or 'recurring'.")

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
        except IndexError:
            print("Task index does not exist. Please try again.")

    elif choice == "4":
        try:
            task_list.mark_completed()
        except IndexError:
            print("Task index does not exist. Please try again.")

    elif choice == "5":
        try:
            task_list.change_title()
        except IndexError:
            print("Task index does not exist. Please try again.")

    elif choice == "6":
        try:
            task_list.change_due_date()
        except IndexError:
            print("Task index does not exist. Please try again.")

    elif choice == "7":
        try:
            task_list.change_description()
        except IndexError:
            print("Task index does not exist. Please try again.")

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
        print("Tasks saved")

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

    elif choice == "13":
        task_list.confirm_exit()

    else:
        print("Invalid option. Please try again.")
```

<br>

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
Do you want to add a normal task or recurring task? (normal/recurring): nw
Invalid choice. Please enter either 'normal' or 'recurring'.
Do you want to add a normal task or recurring task? (normal/recurring): normal
Enter a task title: Submit Assignment
Task description: Submit OOP Assignment
Due date (YYYY-MM-DD): 2025-07-25
Task 'Submit Assignment' added successfully on 2025-07-14 15:53.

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
Select your option (1-13): e
Invalid option. Please try again.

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
Select your option (1-13): 5
The following tasks are still to be done:
0: Task: Submit Assignment | Description: Submit OOP Assignment | Completed: No | Created on: 2025-07-14 | Due: 2025-07-25
Uncompleted Tasks: 1
Enter task number to change title: 5
Invalid number.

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

The `main.py` file is updated to include proper error handling using try-except blocks wherever `get_task` might lead to an IndexError. If the user tries to access a task that does not exist, a friendly message is shown instead of crashing the program.

---

## 3) Putting it together for the ToDoApp

## 🧩 Putting It All Together – Refactoring the ToDoApp

The existing ToDoApp follows several SOLID principles, further improvements can be made—especially in the area of `separating concerns` and reducing `tight coupling`.


Previously, the `main.py` file handled:

* User input/output
* Menu display
* Business logic
* File persistence

This violates the `Single Responsibility Principle` and increases coupling.

![diagram 1](./Images/diagram1.png)

To address this, the app is restructured using the class diagram shown above:

From the UML Diagram, 
#### 1. `CommandLineUI`

* Handles all user input and output (presentation logic).
* Interacts only with `TaskManagerController`.

#### 2. `TaskManagerController`

* Acts as the central control unit for business logic.
* Communicates with `TaskList` and DAO classes.
* Makes the codebase more testable and easier to maintain.

#### 3. `TaskFactory`

* Applies the **Factory Design Pattern**.
* Decides whether to return a `Task` or `RecurringTask` object based on the presence of an `interval`.


Use the code below to create the `TaskFactory` class

```python
class TaskFactory:
    @staticmethod
    def create_task(title: str, date: datetime, **kwargs) -> Task:
        if "interval" in kwargs:
            return RecurringTask(title, date, kwargs["interval"])
        return Task(title, date)
```

and to call the class use

```python
normal_task = TaskFactory.create_task("Do homework", datetime.datetime.now() +
datetime.timedelta(days=3))
recurring_task = TaskFactory.create_task("Go to the gym", datetime.datetime.now(),
interval=datetime.timedelta(days=7))
```

#### 4. `TaskList.check_task_index()`

* Centralizes the logic for checking valid task indexes.
* Helps reduce duplication (DRY principle) across various modules.

```python
def check_task_index(self, ix: int) -> bool:
    return 0 <= ix < len(self.tasks)
```

This structure brings the app closer to a real-world architecture, allowing for easier conversion to a desktop or web-based application in the future.

---

**Task:** Modify the main module to separate the user interface from the business logic. For this, you
should:
- create a new module called ui and create a class within this module called CommandLineUI. This
class should be responsible for handling the user input and output. This includes all the printing of the
menu (within the "_print_menu" method) and the handling of the user input including the "if,
elif, else" statements. This class should not access the TaskList nor Tasks directly, rather it
should call the methods of the TaskManagerController class.
- create a new module called controllers and create a class within this module called
TaskManagerController. This class is responsible for the actual business logic, including the creation
of the task list, adding tasks, completing tasks, etc. This class should not handle the user input or output,
rather it should call the methods of the TaskList and TaskFactory classes and return the results to
the CommandLineUI class.
- use the TaskFactory class everywhere where a task is created.

<br>

### Create a new module ui.py 

```python
from controllers import TaskManagerController
from tasks import TaskFactory
import datetime

class CommandLineUI:
    def _print_menu(self) -> None:
        print("\nTo-Do List Manager") 
        print("1. Add a task") 
        print("2. View tasks") 
        print("3. Select a task")
        print("4. Import tasks")
        print("5. Export tasks")
        print("q. Quit")

    def run(self) -> None:
        name = input("Enter your name: ").strip().capitalize()
        self.controller = TaskManagerController(name)
        print(f"\nWelcome, {name}! Let's manage your tasks.")

        load_default = input("Would you like to load your default task list (tasks.csv)? (y/n): ").lower()
        if load_default == "y":
            try:
                self.controller.load_tasks("tasks.csv")
                print("Default tasks loaded successfully.")
            except FileNotFoundError:
                print("Default task file not found.")

        while True:
            self._print_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self._add_task()
            elif choice == "2":
                self._view_tasks()
            elif choice == "3":
                self._select_task()
            elif choice == "4":
                self._import_tasks()
            elif choice == "5":
                self._export_tasks()
            elif choice == "q":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")

    def _add_task(self):
        title = input("Enter a task title: ").strip()
        input_date = input("Enter due date (YYYY-MM-DD): ")
        try:
            due_date = datetime.datetime.strptime(input_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format.")
            return

        while True:
            recurring = input("Is this a recurring task? (y/n): ").lower()
            if recurring == "y":
                interval_days = int(input("Enter interval in days: "))
                task = TaskFactory.create_task(title, due_date, interval=datetime.timedelta(days=interval_days))
                break
            elif recurring == "n":
                task = TaskFactory.create_task(title, due_date)
                break
            else:
                print("Please enter 'y' or 'n'.")

        self.controller.add_task(task)
        print("Task added successfully.")

    def _view_tasks(self):
        tasks = self.controller.get_all_tasks()
        if not tasks:
            print("No tasks available.")
            return
        for ix, task in tasks:
            print(f"{ix}: {task}")

    def _select_task(self):
        try:
            ix = int(input("Enter task index: "))
            if self.controller.task_list.check_task_index(ix):
                print(f"Selected: {self.controller.task_list.get_task(ix)}")
            else:
                print("Invalid index.")
                return
        except ValueError:
            print("Please enter a valid number.")
            return

        while True:
            print("\n1. Remove task")
            print("2. Edit task")
            print("3. Mark as complete")
            print("q. Back to main menu")
            choice = input("Choice: ")

            if choice == "1":
                self.controller.remove_task(ix)
                print("Task removed.")
                break
            elif choice == "2":
                self._edit_task(ix)
                break
            elif choice == "3":
                self.controller.complete_task(ix)
                print("Task marked as completed.")
                break
            elif choice == "q":
                break
            else:
                print("Invalid choice.")

    def _edit_task(self, ix: int):
        print("1. Change title")
        print("2. Change due date")
        choice = input("Your choice: ")

        if choice == "1":
            new_title = input("Enter new title: ")
            self.controller.task_list.get_task(ix).change_title(new_title)
            print("Title updated.")
        elif choice == "2":
            try:
                new_date = input("Enter new due date (YYYY-MM-DD): ")
                date_obj = datetime.datetime.strptime(new_date, "%Y-%m-%d")
                self.controller.task_list.get_task(ix).change_date_due(date_obj)
                print("Due date updated.")
            except ValueError:
                print("Invalid date format.")
        else:
            print("Invalid choice.")

    def _import_tasks(self):
        path = input("Enter the CSV file path: ")
        try:
            self.controller.load_tasks(path)
            print("Tasks imported Successfully.")
        except FileNotFoundError:
            print("File not found. Please check the path and try again.")

    def _export_tasks(self):
        path = input("Enter path to save CSV file: ")
        try:
            self.controller.save_tasks(path)
            print("Tasks saved.")
        except Exception as e:
            print(f"Error saving file: {e}")

```

<br>

### Create a module `controllers.py`

```python
from tasks import Task, RecurringTask
from task_list import TaskList
from dao import TaskCsvDAO
import datetime

class TaskManagerController:
    def __init__(self, owner: str) -> None:
        self.task_list = TaskList(owner)

    def add_task(self, task: Task) -> None:
        self.task_list.add_task(task)

    def get_all_tasks(self) -> list[tuple[int, Task]]:
        return self.task_list.view_tasks()

    def get_uncompleted_tasks(self) -> list[Task]:
        return self.task_list.uncompleted_tasks

    def remove_task(self, ix: int) -> None:
        self.task_list.remove_task(ix)

    def complete_task(self, ix: int) -> None:
        self.task_list.get_task(ix).mark_completed()

    def save_tasks(self, path: str) -> None:
        dao = TaskCsvDAO(path)
        dao.save_all_tasks(self.task_list.tasks)

    def load_tasks(self, path: str) -> None:
        dao = TaskCsvDAO(path)
        tasks = dao.get_all_tasks()
        for task in tasks:
            self.task_list.add_task(task)

```

### Update `main.py` module

```python
from ui import CommandLineUI

def main():
    ui = CommandLineUI()
    ui.run()

if __name__ == "__main__":
    main()

```

<br>

### Output will be:

```console
Enter your name: group 24

Welcome, Group 24! Let's manage your tasks.

Would you like to load your default task list (tasks.csv)? (y/n): y
Default tasks loaded successfully.

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 2
0: Buy groceries (created: 2024-02-20 00:00:00, due: 2024-02-16 00:00:00, completed: False)
1: Do laundry (created: 2024-02-20 00:00:00, due: 2024-02-22 
00:00:00, completed: False)
2: Clean room (created: 2024-02-20 00:00:00, due: 2024-02-19 
00:00:00, completed: False)
3: Do homework (created: 2024-02-20 00:00:00, due: 2024-02-23 00:00:00, completed: False)
4: Walk dog (created: 2024-02-20 00:00:00, due: 2024-02-25 00:00:00, completed: False)
5: Do dishes (created: 2024-02-20 00:00:00, due: 2024-02-26 00:00:00, completed: False)
6: Go to the gym - Recurring (created: 2024-01-23 00:00:00, due: 2024-02-20 00:00:00, completed: [datetime.datetime(2024, 
2, 13, 0, 0), datetime.datetime(2024, 2, 6, 0, 0), datetime.datetime(2024, 1, 29, 0, 0)], interval: 7 days, 0:00:00)      

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 1
Enter a task title: Submit Assignment
Enter due date (YYYY-MM-DD): 2025-07-10
Is this a recurring task? (y/n): y
Enter interval in days: 2
Task added successfully.

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 2
0: Buy groceries (created: 2024-02-20 00:00:00, due: 2024-02-16 00:00:00, completed: False)
1: Do laundry (created: 2024-02-20 00:00:00, due: 2024-02-22 
00:00:00, completed: False)
2: Clean room (created: 2024-02-20 00:00:00, due: 2024-02-19 
00:00:00, completed: False)
3: Do homework (created: 2024-02-20 00:00:00, due: 2024-02-23 00:00:00, completed: False)
4: Walk dog (created: 2024-02-20 00:00:00, due: 2024-02-25 00:00:00, completed: False)
5: Do dishes (created: 2024-02-20 00:00:00, due: 2024-02-26 00:00:00, completed: False)
6: Go to the gym - Recurring (created: 2024-01-23 00:00:00, due: 2024-02-20 00:00:00, completed: [datetime.datetime(2024, 
2, 13, 0, 0), datetime.datetime(2024, 2, 6, 0, 0), datetime.datetime(2024, 1, 29, 0, 0)], interval: 7 days, 0:00:00)      
7: Submit Assignment - Recurring (created: 2025-07-14 22:25:52.129583, due: 2025-07-10 00:00:00, completed: [], interval: 
2 days, 0:00:00)

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 5
Enter path to save CSV file: tasks.csv
Tasks saved.

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: q
Goodbye!
```

<br>


> **Note:** Always make sure you are in the folder that contains the `ToDoApp` when using the terminal.
> If you're entering the path to `tasks.csv`, use the **full file path** to ensure it can be accessed correctly.

---

<br>

## Conclusion

Here in Week 7, we focused on improving the structure and quality of Python programs using **SOLID principles** and **exception handling**. These ideas help make code easier to understand, update, and fix.

The SOLID principles were explained through examples in the ToDoApp:

- **Single Responsibility Principle** showed that each class should do one job. Separating the user interface from the logic makes the program easier to manage.
- **Open/Closed Principle** allowed new features to be added without changing existing code. For example, new task types can be added by creating new classes.
- **Liskov Substitution Principle** made sure that subclasses like `RecurringTask` could be used in place of `Task` without breaking the program.
- **Interface Segregation Principle** encouraged keeping classes focused and not adding extra methods that aren’t needed.
- **Dependency Inversion Principle** helped reduce direct connections between parts of the program, making it more flexible.

Exception handling was also introduced. This helps the program deal with errors—like when a user enters a wrong task number—without crashing. Using `try` and `except` blocks makes the program more stable and user-friendly.

By applying these principles and techniques, the ToDoApp became more organized, easier to fix, and ready for future improvements. These skills are important for building strong and reliable software.

<br>

---

<br>


You can see the full *`main.py`* code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week7/ToDoAppWeek7/main.py)

You can see the full *`task_list.py`* code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week7/ToDoAppWeek7/task_list.py)

You can see the full *`tasks.py code`* [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week7/ToDoAppWeek7/tasks.py)

You can see the full *`users.py code`* [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week7/ToDoAppWeek7/users.py)

You can see the full *`dao.py`* code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week7/ToDoAppWeek7/dao.py)

You can see the full *`ui.py`* code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week7/ToDoAppWeek7/ui.py)

You can see the full *`controllers.py`* code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week7/ToDoAppWeek7/controllers.py)

You can see the full documentation of the codes in *`doc.py `*code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week7/ToDoAppWeek7/doc.py)

