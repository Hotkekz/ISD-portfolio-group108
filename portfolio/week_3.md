# WEEK 3

# PYTHON FUNCTIONS, SCOPE AND ERRORS

## Learning Outcomes

This introduces the final steps in building simple procedural programs using Python. The exercises focus on creating and using **functions**, understanding **variable scope**, and recognizing common coding mistakes in Python.

A basic **To-Do list application** will be developed at the end, combining key concepts from the past three weeks.

> Completion of this lab is important before moving on to **Object Oriented Programming (OOP)**, which is the next major topic in the course.

---

## Topics Covered

- Defining and calling **functions**
- Understanding **scope** (local vs global variables)
- Using **assertions** for simple testing
- Finding and correcting **common Python errors**

<br>

## 1. Functions and Scope

### **Exercise 1:** Functions in Python 

A `function` is a reusable part of code that does a task. It only runs when it is called. Functions help reduce repetition and make programs more organized.

---

To create a function in Python, use the `def` keyword followed by a name and parentheses.

Example:

```python
def say_hello():
    print("Hello there!")
```

To use the function:

```python
say_hello()

```

The message `'Hello there!'` will be shown when the function is called.


- A `function` can take a value to use inside it. This value is called a `parameter`.

<br>

Example:

```python
def greet(name):
    print("Hi, " + name + "!")
```

Call the function and pass in a name:

```python
greet("Group 108")
```

<br>

- More than one value can be passed to a function.

<br>

Example


```python
def greet_fullname(first, last):
    print("Hello, " + first + " " + last)
```

To call the function:

```python
greet_fullname("Paul", "Doe")
```

- `Arguments` can also be passed by mentioning the name of the `parameter`:

<br>

Example:

```python
greet_fullname(last="Doe", first="Paul")
```

This way, the order does not matter.

<br>

- A parameter can have a default value. If no value is passed, the default is used.

<br>

Example:

```python
def greet_fullname(first, last, school="UWS"):
    print("Hello " + first + " " + last + " from " + school)
```

Call it without passing the school:

```python
greet_fullname("Group", "108")
```

<br>

The Output will be:

```console
Hello Group 108 from UWS
```

<br>

<u>**Task 1:**</u> Create a function called greet_friends. The function should take a list of names as a parameter and print a greeting for each name in the list. The greeting should be "Hello " followed by the name. For example, if the list contains the names `"John"`, `"Jane"` and `"Jack"`, the output should be as follows:

Hello John!<br>
Hello Jane!<br>
Hello Jack!

**Note:** You can use the for loop syntax to iterate over the list of names and use the following list as a starting point:
<br><br>
```python
def greet_friends(friend_list):
    for name in friend_list:
        print (f"Hello {name}!")


friend_list = ["John", "Jane", "Jack"]

greet_friends(friend_list)
```
Output when run:
```console
Hello John!
Hello Jane!
Hello Jack!
```

<br>

## Returning Values from Functions

Functions in Python can also send back a value after running. This returned value can be saved and used later in the program.

---

### Using `return` in a Function

To send a value back from a function, the `return` keyword is used.

Example:

```python
def add_numbers(a, b):
    return a + b
```

The function adds two numbers and returns the result.

The returned value can be stored like this:

```python
result = add_numbers(5, 10)
print(result)  
```

The Output will be:

```console
15
```

<br>

A value can also be saved in a variable inside the function and then returned:


```python
def add_numbers(a, b):
    total = a + b
    return total
```

This works the same way. The variable `total` is only known inside the function. Outside the function, another variable can have the same name without any problem. This is part of a concept called `variable scope`, which will be covered next.

<br>

`Functions` can also return more than one value. Just separate the values with `commas`.

```python
def add_and_multiply(a, b):
    return a + b, a * b
```

Or using variables inside:

```python
def add_and_multiply(a, b):
    total = a + b
    product = a * b
    return total, product
```

To store the results:

```python
sum_result, product_result = add_and_multiply(3, 4)
print(sum_result)   
print(product_result)  
```

The Output will be: 

```console
7
12
```

<br><br>

<u>**Task 2:**</u> Tax Calculation: <br>
1.Define a function called calculate_tax that takes two arguments: income and tax_rate. 
<br>2.Inside the function, calculate the tax amount by multiplying income by tax_rate. 
<br>3.Return the tax amount as the result. 
<br>4.Call the calculate_tax function with an income of 50,000£ and a tax rate of 0.2 and print the calculated tax. 
<br>5.Try using different incomes and tax rates in this function. 
<br><br>

```python
def calculate_tax(income, tax_rate):
    tax_amount = income * tax_rate
    return tax_amount

calc_tax = calculate_tax(50000, 0.2)
print(f"The calculated tax is: {calc_tax}£")
```

Output when run:

```console
The calculated tax is: 10000.0£
```

<br><br>

<u>**Task 3:**</u> Task Compound Interest Calculator Function: 

Create a function called compound_interest() that calculates the total amount of money earned by the investment every year. Here are the specifications: 
1. The function should have three parameters: principal, duration and interest_rate.
2. The function should print the total amount of money earned by the investment every year. 
3. If the interest rate is smaller than 0 or larger than 1 the function should print out a message that says "Please enter a decimal number between 0 and 1" and return None. 
4. If the duration is less than 0 the function should print out a message that says "Please enter a positive number of years" and return None. 
5. The function should use a for loop to calculate the amount of money earned by the investment every year (Hint: use the range function and keep in mind that this starts at 0).  The format of the output should be: "The total amount of money earned by the investment in year Y is X £" where X is the total amount of money earned by the investment and Y the year. 
6. The function should return the final investment value as an integer using the int() function 
7. The formula to calculate the total amount of money earned by the investment for each year is given by:  total_for_the_year = principal * (1 + interest_rate) ** year
8. You can test whether this function works by calling it like this: compound_interest(1000, 5, 0.03) and it should return £1159 for the result in year 5. 

<br>

```python
def compound_interest(principal, duration, interest_rate):
    if (interest_rate < 0 or interest_rate > 1):
        print("Please enter a decimal number between 0 and 1")
        return None

    if (duration < 0):
        print("Please enter a positive number of years")
        return None

    for year in range(0, duration+1):
        # Calculate the total amount of money earned by the investment for each year
        yearly_amount = int(principal * (1 + interest_rate) ** year)
        print(f"The total amount of money earned by the investment in the {year} year is {yearly_amount}£")
    # Return the final investment value as an integer
        return {
            "yearly_amount": yearly_amount,
            "duration": duration
          }

# Testing the compound_interest function

result = compound_interest(1000, 5, 0.03)
print(f"The final investment value after {result['duration']} years is: {result['yearly_amount']}£")

```
Output when run:
```console
The total amount of money earned by the investment in the 0 year is 1000£
The total amount of money earned by the investment in the 1 year is 1030£
The total amount of money earned by the investment in the 2 year is 1060£
The total amount of money earned by the investment in the 3 year is 1092£
The total amount of money earned by the investment in the 4 year is 1125£
The total amount of money earned by the investment in the 5 year is 1159£
The final investment value after 5 years is: 1159£
```

<br><br>


## Exercise 2: Variable Scope

In Python, `scope` refers to where a variable can be used or seen in the code. Some variables are only available inside functions, while others can be used anywhere in the program.

There are two main types of scope:

---

### Local Scope

A variable created `inside` a function only exists there. It cannot be used outside the function.

```python
def greet():
    message = "Hello!"
    print(message)

greet()
# print(message)  
```

This would cause an error because `message` is a local variable. It only works inside the `greet()` function.

<br>

### Global Scope

A `variable` created `outside` any function can be used `anywhere` in the program, even inside functions.

```python
name = "Ada"

def say_name():
    print("Name is:", name)

say_name()  

```

The code will work because name is global

<br>

### Changing Global Variables Inside Functions

By default, Python `does not` allow changing a `global variable` from `inside` a function, unless the `global keyword` is used.

Example:


```python
count = 0

def increase():
    global count
    count += 1

increase()
print(count) 
```

Output:

```console
1
```
<br>

## 2. Optional: Assertions and Errors

### Exercise 3: Using Assertions

An `assertion` is a way to test if something is true in the code. If the condition is not true, Python will stop the program and show an error. This helps find problems early.

Assertions are mostly used while `testing` or `debugging` code.

---

### How It Works

Syntax:

```python
assert condition
```

If the `condition` is true, the program continues. If it is false, Python shows an `AssertionError`.

<br>

Example:

Suppose there is a function that calculates compound interest:

```python
def compound_interest(principal, years, rate):
    return round(principal * (1 + rate) ** years)
```

To test if the function is working correctly:

```python
assert compound_interest(1000, 5, 0.03) == 1159
```

If the result is not 1159, Python will stop and show an error.

<br>

More information on assertations can be found here: https://www.tutorialspoint.com/python/assertions_in_python.htm 

<br><br>

<u>**Task:**</u> - Using Assertions: assert that the compound_interest function returns the expected value for the given input.

<br>

```python
assert compound_interest(1000, 5, 0.03)["yearly_amount"] == 1159
```

Output when run:

```console
The total amount of money earned by the investment in the 0 year is 1000£
The total amount of money earned by the investment in the 1 year is 1030£
The total amount of money earned by the investment in the 2 year is 1060£
The total amount of money earned by the investment in the 3 year is 1092£
The total amount of money earned by the investment in the 4 year is 1125£
The total amount of money earned by the investment in the 5 year is 1159£
```

<br>

### Exercise 4: Identifying and Fixing Common Error


Errors can happen when writing Python code. Some are simple mistakes, while others may take longer to find. This exercise shows how to spot and fix common problems.

---

<br>

**Syntax Errors**

These happen when the code structure is wrong — maybe a bracket is missing or a colon is forgotten.

<br>

Example:

```python
def say_hello()
    print("Hello")
```
 The above code won't run to fix, use the code block below

 ```python
def say_hello():
    print("Hello")
 ```

<br>

**Name Errors**

This error means a variable or function is used before it is created or is misspelled or it is not used but never created.

Example:

```python
print(username)
```

The code above will return a name error. The code block below is the corrected one.

```python
username = "Grace"
print(username)
```

<br>

**Type Errors**

These happen when the wrong data type is used. For example, adding a number to a string.

<br>

Example: Return error


```python
age = 25
print("Age: " + age)
```

Corrected Version

```python
age = 25
print("Age: " + str(age))
```

<br>

**Indentation Errors**

Python uses indentation (spaces or tabs) to show code blocks. Missing or extra spaces can cause errors.

<br>

Example: Return error

```python
def greet():
print("Hi there!")
```

Corrected version

```python
def greet():
    print("Hi there!")
```

<br>

**Value Errors**

Happens when a function gets the right type, but the value is wrong.

Example: Return error

```python
number1 = "5" <br>
number2 = 3 <br>
result = number1 + number2 <br>
print("The sum is:", result)
```

Corrected version

```python
number1 = 5 <br>
number2 = 3 <br>
result = number1 + number2 <br>
print("The sum is:", result)
```

Output when run:


```console
The sum is: 8
```

<br>

<u>**Task:**</u> - Fixing Errors: Copy and paste the following code snippets into your code one by one. Run each and then find and fix the error.

1. Fix the syntax error in the code below so it prints "Hello, World!"
 
pritn("Hello, World!") 
<br><br>

```python
print("Hello World!")
```

Output When run:

```console
Hello World!
```
<br>

---

<br>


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

---

<br>

## Conclusion

In  Week 3, we focused on writing functions in Python, learning how variables work in different parts of a program (called scope), and spotting common mistakes in code. These skills help make programs easier to read, fix, and reuse.

At the end of the week, a simple to-do list program was built. It used functions, loops, lists, and user input to let someone add, view, and remove tasks. This showed how different parts of Python can work together to make a useful tool.

Understanding these ideas is important before moving on to Object-Oriented Programming, which is the next topic in the course.