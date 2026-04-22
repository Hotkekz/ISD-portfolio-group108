# WEEK 8

# DATA STRUCTURES AND ABSTRACT CLASSES

## Learning Outcomes
By the end, a clear understanding will be gained on how to select and apply the right data structures for different problem types. This also includes an introduction to abstract classes and their role in object-oriented programming (OOP) design.

---

## Topics Covered
- Python Tuples  
- Sets  
- Dictionaries  
- Nested Lists  
- Abstract Classes in Python

---

## 1: Data Structures

Data structures are ways of organizing and storing data so we can use them easily and efficiently. 

In Python, the most common data structures include:

- **List** – an ordered, changeable collection of items.
Example: ["apple", "banana", "cherry"]

- **Tuple** – like a list, but cannot be changed (immutable).
Example: ("red", "green", "blue")

- **Set** – an unordered collection of unique items.
Example: {"dog", "cat", "bird"}

- **Dictionary** – stores data as key-value pairs.
Example: {"name": "group 24", "age": 5}

- **Nested List** – a list inside another list; useful for storing table-like data or multiple dimensions.

---

<br>

## Exercise 1: Tuples

A `tuple` in Python is like a `list`, but you `cannot` change it after it is created. It is ordered and immutable (cannot be modified).

**Note:** 
- Tuples use `()` instead of `[]`.

- You can access items using an `index` like in lists.

- You `cannot` add, remove, or change items in a tuple.

- Useful for data that should not change.

### Example: 

```python
# Create a tuple
fruits = ("apple", "banana", "cherry")

fruits[0] = "mango"
```

will generate an error since tuples are immutable in Python


<br>

### Example 2:

```python
# Create a tuple
fruits = ("apple", "banana", "cherry")

# Print the whole tuple
print("My favorite fruits:", fruits)

# Print the second item (index 1)
print("Second fruit:", fruits[1])

# Loop through the tuple
for fruit in fruits:
    print("Fruit:", fruit)

```

Output 

```console
My favorite fruits: ('apple', 'banana', 'grapes')
Second fruit: banana
Fruit: apple
Fruit: banana
Fruit: grapes
```

For more details and exercises on `tuple` visit (https://www.w3schools.com/python/python_tuples.asp)

---

<br>

## Exercise 2: Sets

A `set` in Python is a `collection` of items that is `unordered`, `unindexed`, and does `not` allow duplicates.

- Sets use `{}` like dictionaries, but `without key-value pairs`.

- `No duplicates:` only unique items are stored.

- `Unordered:` the items may appear in any order.

- You can add with `.add()` and remove with `.remove()`.


### Example:

```python
# Create a set
fruits = {"apple", "banana", "orange"}

# Add a new fruit
fruits.add("mango")

# Step 4: Remove a fruit
fruits.remove("banana")

# Step 5: Loop through the set
for fruit in fruits:
    print("Fruit:", fruit)
```

Output

```console
Fruit: orange
Fruit: apple
Fruit: mango
```

<br>

For more details and exercises on `sets` visit (https://www.w3schools.com/python/python_sets.asp)

<br>

---

<br>


## Exercise 3: Dictionaries

A `dictionary` in Python stores data in `key-value` pairs. It's like a real dictionary: you look up a word (the key) to get its meaning (the value).

- Dictionaries use `{}` with `key: value `pairs.

- Access or change a value using `dict[key]`.

- Use `.items()` to loop through key-value pairs.

- Use `del dict[key]` to remove an item.


### Example:

```python
# Create a dictionary
fruits = {
    "apple": "red",
    "banana": "yellow",
    "orange": "orange"
}

# Add a new fruit
fruits["mango"] = "green"

# Change the color of an existing fruit
fruits["apple"] = "green"

# Remove a fruit
del fruits["banana"]

# Loop through and print
for fruit, color in fruits.items():
    print(f"{fruit.capitalize()} is {color}")
```

Output

```console
Apple is green
Orange is orange
Mango is green
```

For more details and exercises on `dictionaries` visit (https://www.w3schools.com/python/python_dictionaries.asp
)

---

<br>

**Task 1:** Tuples
Assuming we have two variables: a and b. We want to swap their values without using a temporary variable.

```python
a = 5
b = 10
```

Write a program that swaps the values of a and b using a tuple (or two).


### Solution:

```python
a = 5
b = 10

# Swap using tuple
a, b = b, a

# Output the result
print("a =", a)
print("b =", b)
```

- `a, b = b, a` is a tuple unpacking technique.

- a, b = b, a creates a temporary tuple `(b, a)` and unpacks it back into a and b

---

<br>

### Task 2: Sets
Given two sets of names:

```python
set1 = {"Tom", "Jerry", "Hewey", "Dewey", "Louie"}
set2 = {"Tom", "Garfield", "Snoopy", "Hewey", "Dewey"}
```

Write code that compares the two sets and only returns the names that are in both sets.


### Solution

```python
set1 = {"Tom", "Jerry", "Hewey", "Dewey", "Louie"}
set2 = {"Tom", "Garfield", "Snoopy", "Hewey", "Dewey"}

common_names = set1.intersection(set2)
print(common_names)
```

Output

```console
{'Dewey', 'Tom', 'Hewey'}
```

---

<br>

### Task 3: Dictionaries
Create a function called histogram that takes a list as a parameter and returns a dictionary where the keys are the elements of the list and the values are the number of times the element appears in the list.

For example, if the list is [1, 2, 3, 1, 2, 3, 4], the function should return {1: 2, 2: 2, 3: 2, 4: 1}.
You can use the following list to test your function:

```python
my_list = [1, 2, 3, 1, 2, 3, 4]
assert histogram(my_list) == {1: 2, 2: 2, 3: 2, 4: 1}
```

<br>

### Solution:

```python
def histogram(lst):
    counts = {}
    for item in lst:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1
    return counts

# Test the function
my_list = [1, 2, 3, 1, 2, 3, 4]
assert histogram(my_list) == {1: 2, 2: 2, 3: 2, 4: 1}
```

**Note: ** If the function returns the correct dictionary, the program runs quietly without printing anything.

---

<br>

## 2. Abstract Classes

Abstract classes are like templates for other classes. They define some `methods` and `properties` that `child` classes must have, but `do not` give the full details. You `can not `create an object directly from an abstract class — only from its children.

The main idea is to hide the complicated parts and just show what is important. `Abstract classes` make sure that every child class has certain methods and attributes. This way, you know the child classes will behave in a certain way, even if they do things differently inside.

In Python, to make an abstract class, you import `ABC` and `abstractmethod` from the `abc` module. Then, you make your class inherit from `ABC` and mark any method you want the children to implement with `@abstractmethod`. These methods have no code in the abstract class.

### Example:

```python
from abc import ABC, abstractmethod

class Dice(ABC):
    def __init__(self) -> None:
        self.face = None  

    @abstractmethod
    def roll(self) -> int:
        pass  
```

Here:

- `Dice` is an abstract class because it inherits from `ABC`.

- The `roll` method is empty here but must be implemented by any dice you create.

- The `face` attribute is set up for all dice.

This setup means all dice will have a roll method and a face attribute, but the exact way rolling works can be different for each dice type.

<br>

### Example2:

Learn about `random` module in python: (https://www.w3schools.com/python/module_random.asp)

Create a child class called `SixSidedDice` that represents a dice with six sides. This class will fill in the roll method from the abstract Dice class by generating a random number from 1 to 6, just like a real dice.

To get random numbers in Python, we use the `random` module. Specifically, we use `randint(a, b)` which gives a random number between a and b (including both).

```python
from random import randint

class SixSidedDice(Dice):
    def roll(self) -> int:
        self.face = randint(1, 6)  
        return self.face
```

Here:

- `SixSidedDice` inherits from the abstract `Dice` class.

- It implements the `roll` method by using `randint(1, 6) ` to simulate rolling a dice.

- The result is stored in `self.face` and then returned.


---

<br>

**Task:** Create a new instance of this class. Using your `histogram` method from the previous task, roll the
dice 1000 times and store the results in a list. Then, use the histogram method to create a histogram of
the results. You should see that the results are approximately evenly distributed between 1 and 6. If you
have done this correctly, you can be sure that the roll method has been implemented correctly and that
the face attribute has been set correctly.

The beauty of this is that we can not only create a `SixSidedDice` class, but we can create any other
`dice` class that inherits from the parent Dice class and can always ensure that we have a roll method
and a face attribute. For example, we could create a `TenSidedDice` class, a `TwentySidedDice` class,
etc. and be sure that they all have the same interface. This also aligns with polymorphism, which is the
ability of an object to take on many forms. In this case, we can use the same method to roll the dice, but
the actual implementation of the method is different for each class.

<br>

### Solutions

<br>

![diagram 1](./Images/diagram1.png)

```python
from abc import ABC, abstractmethod
from random import randint

# Define the abstract Dice class
class Dice(ABC):
    def __init__(self):
        self.face = None  

    @abstractmethod
    def roll(self) -> int:
        pass  

# Create the SixSidedDice class
class SixSidedDice(Dice):
    def roll(self) -> int:
        self.face = randint(1, 6)
        return self.face

# Define the histogram function
def histogram(lst):
    counts = {}
    for item in lst:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1
    return counts

# Test the histogram function
my_list = [1, 2, 3, 1, 2, 3, 4]
assert histogram(my_list) == {1: 2, 2: 2, 3: 2, 4: 1}

# Create an instance of SixSidedDice
dice = SixSidedDice()

# Roll the dice 1000 times and store the results
roll_results = [dice.roll() for _ in range(1000)]

# Generate and print the histogram of the results
result_histogram = histogram(roll_results)

print("Dice roll after 1000 rolls:")
for face in sorted(result_histogram):
    print(f"{face}: {result_histogram[face]}")
```

Output

```console
Dice roll frequency after 1000 rolls:
1: 159
2: 170
3: 174
4: 177
5: 139
6: 181
```

---

<br>

**Task:** Create a class called `TenSidedDice` that inherits from the Dice class. Implement the roll method
to return a random number between 1 and 10. Then, create an instance of this class and call the roll
method 1000 times. Store the results in a list and use the histogram method to create a `histogram` of
the results. You should see that the results are approximately evenly distributed between 1 and 10.

<br>

### Solution:

![Diagram 2](./Images/diagram2.png)

<br>

```python
from abc import ABC, abstractmethod
from random import randint

# Base abstract class
class Dice(ABC):
    def __init__(self):
        self.face = None

    @abstractmethod
    def roll(self) -> int:
        pass

# Histogram function
def histogram(lst):
    counts = {}
    for item in lst:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1
    return counts

# New TenSidedDice class
class TenSidedDice(Dice):
    def roll(self) -> int:
        self.face = randint(1, 10)
        return self.face

# Create instance of TenSidedDice
ten_dice = TenSidedDice()

# Roll 1000 times and collect results
results = [ten_dice.roll() for _ in range(1000)]

# Generate histogram
result_hist = histogram(results)

# Print the histogram
print("Ten-sided dice roll results (1000 rolls):")
for face in sorted(result_hist):
    print(f"{face}: {result_hist[face]}")
```

Output:

```console
Ten-sided dice roll results (1000 rolls):
1: 102
2: 87
3: 113
4: 114
5: 96
6: 110
7: 101
8: 84
9: 97
10: 96
```

---

<br>



## 2. Portfolio Exercises

### Portfolio Exercise 5

Next to the Standard, and Recurring task, we want to add further task types.
For this portfolio exercise, you must add a `PriorityTask` class that represents a task with a priority
level. This level can be stored as an integer ranging from 1 to 3 (and you should ensure using suitable
means that no other value can be stored within this attribute). The task should then also have an
attribute that allows us to map from the integer values to strings (e.g. ('low', 'medium', 'high')) for better
readability. You also want to ensure that you include a suitable string representation of this class that
uses the mapping attribute and returns the task details and its priority as well as suitable type
annotations.

<br>

![Diagram 3](./Images/diagram3.png)

<br>

Let's update some of the files to include `PriorityTask`

<br>

### `save_all_tasks` and `get_all_tasks()`, Updated `dao.py` 

```python
from tasks import Task, RecurringTask, PriorityTask, TaskFactory
import datetime
from abc import ABC, abstractmethod
import csv

class TaskDAO(ABC):
    @abstractmethod
    def get_all_tasks(self) -> list[Task]:
        pass

    @abstractmethod
    def save_all_tasks(self, tasks: list[Task]) -> None:
        pass

class TaskTestDAO(TaskDAO):
    def __init__(self, storage_path: str) -> None:
        self.storage_path = storage_path

    def get_all_tasks(self) -> list[Task]:
        task_list =[
            Task("Buy groceries", datetime.datetime.now() - datetime.timedelta(days=4)),
            Task("Do laundry", datetime.datetime.now() - datetime.timedelta(days=-2)),
            Task("Clean room", datetime.datetime.now() + datetime.timedelta(days=-1)),
            Task("Do homework", datetime.datetime.now() + datetime.timedelta(days=3)),
            Task("Walk dog", datetime.datetime.now() + datetime.timedelta(days=5)),
            Task("Do dishes", datetime.datetime.now() + datetime.timedelta(days=6))
        ]

        # sample recurring task
        r_task = RecurringTask("Go to the gym", datetime.datetime.now(), datetime.timedelta(days=7))
        # propagate the recurring task with some completed dates
        r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=7))
        r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=14))
        r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=22))
        r_task.date_created = datetime.datetime.now() - datetime.timedelta(days=28)

        task_list.append(r_task)

        return task_list

    def save_all_tasks(self, tasks: list[Task]) -> None:
        pass


class TaskCsvDAO(TaskDAO):
    def __init__(self, storage_path: str) -> None:
        self.storage_path = storage_path

        self.fieldnames = ["title", "type", "date_due", "completed", "interval", "completed_dates", "date_created", "priority"]

    def get_all_tasks(self) -> list[Task]:
        task_list : list[Task]= []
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
                priority_str = row.get("priority", "")

                task: Task | RecurringTask # declare the type of task as Task or RecurringTask for the type checker
                
                if task_type == "RecurringTask":
                    interval_days = int(task_interval.split(" ")[0]) if task_interval else 0
                    task = TaskFactory.create_task(
                        task_title,
                        datetime.datetime.strptime(task_date_due, "%Y-%m-%d"),
                        interval=datetime.timedelta(days=interval_days)
                    )
                    if isinstance(task, RecurringTask):
                        if task_completed_dates and task_completed_dates.strip():
                            raw_dates = [d.strip() for d in task_completed_dates.split(",") if d.strip()]
                            task.completed_dates = [datetime.datetime.strptime(d, "%Y-%m-%d") for d in raw_dates]
                        else:
                            task.completed_dates = []

                elif task_type == "PriorityTask":
                    priority_value = int(priority_str) if priority_str.isdigit() else 1
                    task = TaskFactory.create_task(
                        task_title,
                        datetime.datetime.strptime(task_date_due, "%Y-%m-%d"),
                        priority=priority_value
                    )
                    
                else:
                    task = TaskFactory.create_task(
                        task_title,
                        datetime.datetime.strptime(task_date_due, "%Y-%m-%d")
                    )

                task.date_created = datetime.datetime.strptime(task_date_created, "%Y-%m-%d")
                task.completed = True if task_completed.lower() == "true" else False
                
                task_list.append(task)
        return task_list



    def save_all_tasks(self, tasks: list[Task]) -> None:
        with open(self.storage_path, "w", newline='') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames)
            writer.writeheader()
            for task in tasks:
                row = {}


                row["title"] = task.title
                row["type"] = "RecurringTask" if isinstance(task, RecurringTask) else "Task"
                row["date_due"] = task.date_due.strftime("%Y-%m-%d")
                row["completed"] = str(task.completed)
                row["interval"]  = str(task.interval) if isinstance(task, RecurringTask) else ""
                row["completed_dates"] = ",".join([date.strftime("%Y-%m-%d") for date in task.completed_dates]) if isinstance(task, RecurringTask) else ""
                row["date_created"] = task.date_created.strftime("%Y-%m-%d")
                row["priority"] = str(task.priority) if isinstance(task, PriorityTask) else ""
                writer.writerow(row)
            

```

<br>

### Update `add_task` in `ui.py`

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
            task_type = input("Is this (s)tandard, (r)ecurring or (p)riority task? (s/r/p): ").lower()
            if task_type == "r":
                interval_days = int(input("Enter interval in days: "))
                task = TaskFactory.create_task(title, due_date, interval=datetime.timedelta(days=interval_days))
                break
            elif task_type == "p":
                try:
                    priority = int(input("Enter priority (1: low, 2: medium, 3: high): "))
                    task = TaskFactory.create_task(title, due_date, priority=priority)
                    break
                except ValueError:
                    print("Invalid priority number.")
            elif task_type == "s":
                task = TaskFactory.create_task(title, due_date)
                break
            else:
                print("Please enter 's', 'r' or 'p'.")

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

Output:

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
0: qgshb (created: 2025-07-18 00:00:00, due: 2020-02-09 00:00:00, completed: False)

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 4
Enter the CSV file path: tasks.csv
Tasks imported Successfully.

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 2
0: qgshb (created: 2025-07-18 00:00:00, due: 2020-02-09 00:00:00, completed: False)
1: qgshb (created: 2025-07-18 00:00:00, due: 2020-02-09 00:00:00, completed: False)

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 1
Enter a task title: Submit OOP Assignment
Enter due date (YYYY-MM-DD): 2025-07-18
Is this (s)tandard, (r)ecurring or (p)riority task? (s/r/p): p
Enter priority (1: low, 2: medium, 3: high): 3
Task added successfully.

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 2
0: qgshb (created: 2025-07-18 00:00:00, due: 2020-02-09 00:00:00, completed: False)
1: qgshb (created: 2025-07-18 00:00:00, due: 2020-02-09 00:00:00, completed: False)
2: Submit OOP Assignment - Priority (high) (created: 2025-07-18 00:23:05.237766, due: 2025-07-18 00:00:00, completed: False)

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice:
```

---

<br>

### Portfolio Exercise 6

Integrate the `PriorityTask` into the `ToDo` App. Ensure that all relevant components of this app can
use the new `PriorityTask` including:
- The TaskFactory
- The CommandLineUI
- The DAO

<br>


![Diagram 4](./Images/diagram4.png)

Update `tasks.py to include the `PriorityTask` class 

`PriorityTask` class

```python
import datetime
from typing import Any
from abc import ABC, abstractmethod

class AbstractTask(ABC):
    @abstractmethod
    def change_title(self, new_title: str) -> None:
        pass

    @abstractmethod
    def change_date_due(self, date_due: datetime.datetime) -> None:
        pass

    @abstractmethod
    def mark_completed(self) -> None:
        pass

    @abstractmethod
    def __str__(self) -> str:
        pass

class Task(AbstractTask):
    def __init__(self, title: str, date_due: datetime.datetime):
        self.title = title
        self.date_created = datetime.datetime.now()
        self.completed = False
        self.date_due = date_due

    def change_title(self, new_title: str) -> None:
        self.title = new_title

    def change_date_due(self, date_due: datetime.datetime) -> None:
        self.date_due = date_due

    def mark_completed(self) -> None:
        self.completed = True

    def __str__(self) -> str:
        return f"{self.title} (created: {self.date_created}, due: {self.date_due}, completed: {self.completed})"

class RecurringTask(Task):
    def __init__(self, title: str, date_due: datetime.datetime, interval: datetime.timedelta):
        super().__init__(title, date_due)
        self.interval = interval
        self.completed_dates: list[datetime.datetime] = []

    def _compute_next_due_date(self) -> datetime.datetime:
        return self.date_due + self.interval

    def mark_completed(self) -> None:
        self.completed_dates.append(datetime.datetime.now())
        self.date_due = self._compute_next_due_date()

    def __str__(self) -> str:
        return f"{self.title} - Recurring (created: {self.date_created}, due: {self.date_due}, completed: {self.completed_dates}, interval: {self.interval})"

class PriorityTask(Task):
    PRIORITY_MAP: dict[int, str] = {1: "low", 2: "medium", 3: "high"}

    def __init__(self, title: str, date_due: datetime.datetime, priority: int):
        super().__init__(title, date_due)
        if priority not in self.PRIORITY_MAP:
            raise ValueError("Priority must be 1 (low), 2 (medium), or 3 (high)")
        self.priority: int = priority

    def __str__(self) -> str:
        priority_str = self.PRIORITY_MAP[self.priority]
        return (f"{self.title} - Priority ({priority_str}) "
                f"(created: {self.date_created}, due: {self.date_due}, completed: {self.completed})")

class TaskFactory:
    @staticmethod
    def create_task(title: str, date: datetime.datetime, **kwargs: Any) -> Task:
        if "interval" in kwargs:
            return RecurringTask(title, date, kwargs["interval"])
        elif "priority" in kwargs:
            return PriorityTask(title, date, kwargs["priority"])
        else:
            return Task(title, date)


```

### `ui.py`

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
            task_type = input("Is this (s)tandard, (r)ecurring or (p)riority task? (s/r/p): ").lower()
            if task_type == "r":
                interval_days = int(input("Enter interval in days: "))
                task = TaskFactory.create_task(title, due_date, interval=datetime.timedelta(days=interval_days))
                break
            elif task_type == "p":
                try:
                    priority = int(input("Enter priority (1: low, 2: medium, 3: high): "))
                    task = TaskFactory.create_task(title, due_date, priority=priority)
                    break
                except ValueError:
                    print("Invalid priority number.")
            elif task_type == "s":
                task = TaskFactory.create_task(title, due_date)
                break
            else:
                print("Please enter 's', 'r' or 'p'.")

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

### `dao.py`

```python
from tasks import Task, RecurringTask, PriorityTask, TaskFactory
import datetime
from abc import ABC, abstractmethod
import csv

class TaskDAO(ABC):
    @abstractmethod
    def get_all_tasks(self) -> list[Task]:
        pass

    @abstractmethod
    def save_all_tasks(self, tasks: list[Task]) -> None:
        pass

class TaskTestDAO(TaskDAO):
    def __init__(self, storage_path: str) -> None:
        self.storage_path = storage_path

    def get_all_tasks(self) -> list[Task]:
        task_list =[
            Task("Buy groceries", datetime.datetime.now() - datetime.timedelta(days=4)),
            Task("Do laundry", datetime.datetime.now() - datetime.timedelta(days=-2)),
            Task("Clean room", datetime.datetime.now() + datetime.timedelta(days=-1)),
            Task("Do homework", datetime.datetime.now() + datetime.timedelta(days=3)),
            Task("Walk dog", datetime.datetime.now() + datetime.timedelta(days=5)),
            Task("Do dishes", datetime.datetime.now() + datetime.timedelta(days=6))
        ]

        # sample recurring task
        r_task = RecurringTask("Go to the gym", datetime.datetime.now(), datetime.timedelta(days=7))
        # propagate the recurring task with some completed dates
        r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=7))
        r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=14))
        r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=22))
        r_task.date_created = datetime.datetime.now() - datetime.timedelta(days=28)

        task_list.append(r_task)

        return task_list

    def save_all_tasks(self, tasks: list[Task]) -> None:
        pass

class TaskCsvDAO(TaskDAO):
    def __init__(self, storage_path: str) -> None:
        self.storage_path = storage_path
        self.fieldnames = [
            "title", "type", "date_due", "completed",
            "interval", "completed_dates", "date_created", "priority"
        ]

    def get_all_tasks(self) -> list[Task]:
        task_list: list[Task] = []

        with open(self.storage_path, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                # Extract common fields
                title = row["title"]
                task_type = row["type"]
                due_date = datetime.datetime.strptime(row["date_due"], "%Y-%m-%d")
                completed = row["completed"].lower() == "true"
                date_created = datetime.datetime.strptime(row["date_created"], "%Y-%m-%d")

                # Optional fields
                interval_str = row.get("interval", "")
                completed_dates_str = row.get("completed_dates", "")
                priority_str = row.get("priority", "")

                # Create the correct task type
                if task_type == "RecurringTask":
                    interval_days = int(interval_str.split(" ")[0]) if interval_str else 0
                    task = TaskFactory.create_task(title, due_date, interval=datetime.timedelta(days=interval_days))

                    # Safely set completed_dates if it's a RecurringTask
                    if isinstance(task, RecurringTask):
                        if completed_dates_str.strip():
                            raw_dates = [d.strip() for d in completed_dates_str.split(",") if d.strip()]
                            task.completed_dates = [
                                datetime.datetime.strptime(d, "%Y-%m-%d") for d in raw_dates
                            ]
                        else:
                            task.completed_dates = []

                elif task_type == "PriorityTask":
                    priority = int(priority_str) if priority_str.isdigit() else 1
                    task = TaskFactory.create_task(title, due_date, priority=priority)

                else:  # Standard Task
                    task = TaskFactory.create_task(title, due_date)

                # Set common fields
                task.completed = completed
                task.date_created = date_created

                task_list.append(task)

        return task_list

    def save_all_tasks(self, tasks: list[Task]) -> None:
        with open(self.storage_path, "w", newline='') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames)
            writer.writeheader()

            for task in tasks:
                row = {
                    "title": task.title,
                    "type": "Task",
                    "date_due": task.date_due.strftime("%Y-%m-%d"),
                    "completed": str(task.completed),
                    "interval": "",
                    "completed_dates": "",
                    "date_created": task.date_created.strftime("%Y-%m-%d"),
                    "priority": ""
                }

                # Handle RecurringTask fields
                if isinstance(task, RecurringTask):
                    row["type"] = "RecurringTask"
                    row["interval"] = str(task.interval)
                    row["completed_dates"] = ",".join([
                        date.strftime("%Y-%m-%d") for date in task.completed_dates
                    ])

                # Handle PriorityTask fields
                elif isinstance(task, PriorityTask):
                    row["type"] = "PriorityTask"
                    row["priority"] = str(task.priority)

                writer.writerow(row)
```

Output :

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
0: qgshb (created: 2025-07-18 00:00:00, due: 2020-02-09 00:00:00, completed: False)

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 1
Enter a task title: Submit OOP Assignment      
Enter due date (YYYY-MM-DD): 2025-07-18
Is this (s)tandard, (r)ecurring or (p)riority task? (s/r/p): p
Enter priority (1: low, 2: medium, 3: high): 3
Task added successfully.

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 2
0: qgshb (created: 2025-07-18 00:00:00, due: 2020-02-09 00:00:00, completed: False)
1: Submit OOP Assignment - Priority (high) (created: 2025-07-18 14:22:21.722906, due: 2025-07-18 00:00:00, completed: False)

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 1
Enter a task title: Test
Enter due date (YYYY-MM-DD): 2025-07-18
Is this (s)tandard, (r)ecurring or (p)riority task? (s/r/p): s
Task added successfully.

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 2
0: qgshb (created: 2025-07-18 00:00:00, due: 2020-02-09 00:00:00, completed: False)
1: Submit OOP Assignment - Priority (high) (created: 2025-07-18 14:22:21.722906, due: 2025-07-18 00:00:00, completed: False)
2: Test (created: 2025-07-18 14:22:49.458093, due: 2025-07-18 00:00:00, completed: False)

To-Do List Manager
1. Add a task
2. View tasks
3. Select a task
4. Import tasks
5. Export tasks
q. Quit
Enter your choice: 3
Enter task index: 2
Selected: Test (created: 2025-07-18 14:22:49.458093, due: 2025-07-18 00:00:00, completed: False)

1. Remove task
2. Edit task
3. Mark as complete
q. Back to main menu
Choice: 3
Task marked as completed.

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
Enter your choice:
```
<br>

---

<br>

## Conclusion

In Week 8, we focus on learning how to store and organize data using **data structures**, and how to use **abstract classes** to build better programs.

Data structures help keep information in order so it can be used easily. The main types covered were:

- **Tuples** – like lists, but you can’t change them after they’re made. Good for storing fixed data.
- **Sets** – hold unique items with no order. Useful when you don’t want duplicates.
- **Dictionaries** – store data in pairs, like a name and its meaning. You use a key to find the value.
- **Nested lists** – lists inside other lists. Helpful for storing grouped or table-like data.

Each type is useful for different tasks, and knowing when to use them makes coding easier and faster.

The second part of the week introduced **abstract classes**. These are special classes that act like a guide for other classes. They don’t do anything by themselves but tell other classes what they must include. This helps keep the code organized and makes sure all parts of the program follow the same rules.

These ideas were added to the ToDoApp to make it stronger and easier to manage. Using the right data structures and abstract classes helps build programs that are clean, flexible, and ready for future updates.

---

<br>

You can see the full *`main.py`* code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week8/ToDoAppWeek8/main.py)

You can see the full *`task_list.py`* code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week8/ToDoAppWeek8/task_list.py)

You can see the full *`tasks.py code`* [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week8/ToDoAppWeek8/tasks.py)

You can see the full *`users.py code`* [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week8/ToDoAppWeek8/users.py)

You can see the full *`dao.py`* code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week8/ToDoAppWeek8/dao.py)

You can see the full *`ui.py`* code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week8/ToDoAppWeek8/ui.py)

You can see the full *`controllers.py`* code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week8/ToDoAppWeek8/controllers.py)

You can see the full documentation of the codes in *`doc.py `*code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week8/ToDoAppWeek8/doc.py)
