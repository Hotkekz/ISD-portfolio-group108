
# Week 

# INTRODUCTION TO PYTHON PROGRAMMING II

## Main Topics covered

- Making comparisons and using conditionals  
- Working with lists  
- Writing loops  
- Handling user input  

## Section 1. Comparisons and Conditionals

## Comparing Values and Making Decisions

This section introduces how Python checks if something is true or false using comparison operators and conditional statements.

It includes:

- Using operators like `==`, `!=`, `<`, `>`, `<=`, and `>=` to compare values 


- Controlling what the program does based on different conditions using `if`, `elif`, and `else`


### **Exercise 1:** Comparison Operators 

<u>**Task:**</u> Follow [this link](https://www.w3schools.com/python/gloss_python_comparison_operators.asp) and click on the Try It button for each of the comparison operators. Change the values for each x variable to make the comparisons false. After this, you should be able to build your comparisons successfully based on variable


```python
# The == operator checks for equality.
# The != operator checks for inequality.
# The > operator checks if the left operand is greater than the right operand.
# The < operator checks if the left operand is less than the right operand.
# The >= operator checks if the left operand is greater than or equal to the right operand.
# The <= operator checks if the left operand is less than or equal to the right operand.

x = 10
y = 4
print(x == y) 

x = 10
y = 10
print(x != y) # Returns False because 10 is equals to 10


x = 4
y = 10
print(x > y) # Returns False because 4 is not greater than 10


x = 10
y = 4
print(x < y) # Returns False because 10 is not less than 4


x = 4
y = 10
print(x >= y) # Returns False because 4 is not greater than or equal to 10


x = 10
y = 4
print(x <= y) # Returns False because 10 is not less than or equal to 4
```
Output when run:
``` console
False
False
False
False
False
False
```

<br>

### **Exercise 2:** Logical Operators
## Combining Conditions with Logical Operators

Sometimes a single comparison is not enough. For example, to check if a number is between 20 and 30, two conditions need to be combined.

Python uses these logical operators to do that:

- `and`: True only if both sides are True  
- `or`: True if at least one side is True  
- `not`: Flips the result — True becomes False, and False becomes True

### Example

```python
age = 25

if age > 20 and age < 30:
    print("Age is between 21 and 29")
```

<br>

<u>**Task**</u> Follow [this link](https://www.w3schools.com/python/gloss_python_comparison_operators.asp)  and click on the Try It button for each of the comparison operators. Change the values for each x variable to make the comparisons false. After this, you should be able to build your comparisons successfully based on variable

```python
Age = 64

print(Age > 15 and Age < 60)  

print(Age > 15 or Age > 60)  # Returns True if Age is greater than 15 or Height is greater than 5.5

print (not(Age > 15 and Age < 60))  # Returns True if Age is greater than 15 and Height is not greater than 5.5

print (not(Age > 15 or Age > 60))  # Returns True if Age is not greater than 15 and Height is not greater than 5.5
```

Output when run:
``` console
False
True 
True 
False
```

<br>

### **Exercise 3:** If - Conditionals

Conditional statements let a program make decisions and run different code based on certain conditions.

The `if` statement checks if a condition is true. If it is, the code inside runs.

### Example

```python
temperature = 30

if temperature > 25:
    print("It's a hot day")
```

More options can be added using elif (else if) and else.


```python
if temperature > 25:
    print("It's a hot day")
elif temperature > 15:
    print("It's a warm day")
else:
    print("It's cold")
```



<u>**Task:**</u> Run this program twice, 


```python
age = 19
age_group = "child"

if age > 18:
    age_group = "adult"
    print(f"The age group is {age_group}")
```

once with the given age and once when you change the age to something below 18. Observe the output and you will see that depending on the age, the age_group changes

<br>


```python
# The code checks the age of the user and assigns them to an age group based on their age.
age = int(input("Enter your age: "))
age_group = "child"

if (age >= 18):
    age_group = "adult"
    print(f"You are {age} years old, you are an {age_group}, and you can vote")
else: 
    print(f"You are not eligible to vote yet, You are a {age_group}, please wait until you turn 18.")

```

Output when run:

``` console
Enter your age: 19
You are 19 years old, you are an adult, and you can vote

Enter your age: 16
You are not eligible to vote yet, You are a child, please wait until you turn 18.
```

<br>

### **Exercise 4:** if – else Conditionals


The `if – else` statement is used when a program needs to choose between two options.

If the condition is true, one block of code runs. If it's false, the other block runs instead.

<br>

<u>**Task:**</u> Run this program twice, once with the given wind speed and once when you change the speed to something below 10. Observe the output and you will see that depending on the wind speed, different parts will be executed. 


``` python
# Allow the users enter the wind speed
wind_speed = int(input("Enter the wind_speed: "))

if wind_speed < 11: 
    print("The wind speed is low. It's a calm day, you can go outside and enjoy the weather.")
else: 
    print("The wind speed is high. It's a windy day, you should stay indoors or be cautious if you go outside.")
```

<br>

Output when run:
``` console
Enter the wind_speed: 15
The wind speed is high. It's a windy day, you should stay indoors or be cautious if you go outside.
```

```console
Enter the wind_speed: 9
The wind speed is low. It's a calm day, you can go outside and enjoy the weather.
```

<br>

### **Exercise 5:** if – elif – else Conditionals

Some decisions involve more than two options. The `if – elif – else` structure helps the program pick one action from several possibilities.

Each condition is checked in order. The first one that is true gets executed, and the rest are skipped.

### Example

```python
speed = 85

if speed < 40:
    print("Too slow")
elif speed < 70:
    print("Speed is okay")
elif speed < 100:
    print("Going fast")
else:
    print("Too fast – slow down!")
```

The example checks how fast something is moving and gives a message based on the speed range.


<br>

### **Exercise 6:** Summary Tasks 

<u>**Task:**</u> To understand how to use conditionals better in python, checkout (https://www.w3schools.com/python/python_conditions.asp)

**Task Compare Temperatures:**
    
    1) Create two variables, temperature1 and temperature2, and assign different values to them.
    2) Use an if statement to check if the temperatures are equal and print a corresponding message.
    3) Use an else statement to print a message if the temperatures are not equal.
    4) Run the code and see if your statement has been built correctly.

<br>
1) Create two variables, temperature1 and temperature2, and assign different values to them.

<br>

```python
temperature1 = input("Enter the first temperature: ")
temperature2 = input("Enter the second temperature: ")
```

<br>
2) Use an if statement to check if the temperatures are equal and print a corresponding message.

<br>

```python
if  temperature1 == temperature2:
    print("Yes!! The two Temperatures are the same")
```

<br>
3) Use an else statement to print a message if the temperatures are not equal.

<br>

```python
else:
    print("No!! The two Temperatures are not the same")
```

Output when run:
```console
Enter the first temperature: 40
Enter the second temperature: 45
No!! The two Temperatures are not the same 
```

```console
Enter the first temperature: 100
Enter the second temperature: 100
Yes!! The two Temperatures are the same
```

<br>

## **2. PYTHON LISTS**

Lists in Python are used to store multiple items in a single variable. They are one of the most common and flexible data structures in Python and they can contain items of different types such as `strings`, `numbers`, or `even other lists`. Lists are `ordered,` `changeable (mutable)`, and `allow duplicate values`.

They are created using square `brackets []`, and individual items are separated by `commas`.

<br>

### **Exercise 1:** Creating a list

### Examples

```python
numbers = [10, 20, 30, 40]
fruits = ["mango", "pear", "pineapple"]
mixed = [42, "hello", False, 3.14]
```

Lists can also be built from other variables:

```python
height1 = 160
height2 = 172
heights = [height1, height2]
```

It is also possible to have a list that contains other lists:

```python
colors = [["red", "blue"], ["black", "white"]]
```

In this case, each inner list is a group within the main list.

<br>

<u>**Task:**</u> Create a list in the variable city_list. It should contain the following items in this order:
"Glasgow", "London", "Edinburgh”.

```python
city_list = ["Glasgow", "London", "Edinburgh"]
```

<br>

### **Exercise 2:** Accessing a list

Items in a list can be accessed using their position (called an `index`) inside square brackets `[]` after the list name.

- Lists start counting from 0, so the first item is at index 0, the second at index 1, and so on.
- Trying to access an index that does not exist will cause an error.

<br>

#### <u>Example:</u>

```python
fruits = ["apple", "banana", "cherry"]

first_fruit = fruits[0]   # "apple"
second_fruit = fruits[1]  # "banana"
```

- **Slicing: Accessing Multiple Items**
A range of items can be accessed using slicing with two indexes separated by a colon :. The start index is included, but the end index is excluded.

```python
some_fruits = fruits[0:2]  # ["apple", "banana"]

```

- **Negative Indexing**
Negative numbers can be used to count backwards from the end of the list:

```python
last_fruit = fruits[-1]  # "cherry"

```
This gets the last item in the list.


**Note:** Once accessed, these list items can be used like any other value in the program.

<br>

**<u>Task:</u>** Print the third item in the city_list list. Then print the last two items in the city_list list as well using slicing.

```python
# Printing the length of the list
city_length = len(city_list)
print(f"The number of city in the list is {city_length}.")

# Printing the last city in the list
last_item_list = city_list[city_length - 1]
print(f"The the third city in the list is {last_item_list}.") # This will return "The third city in the list is Edinburgh"

# To achieve the above also, we could also do the following
last_item_list = city_list[-1]
print(f"The the third city in the list is {last_item_list}.") # This will return "The third city in the list is Edinburgh".

# Printing the last two city in the list
last_two_city = city_list[1:3]
print(last_two_city)
print(f"The the last two city in the list is {last_two_city[0]} and {last_two_city[1]}.") # This will return "The last two city in the list is London and Edinburgh".
```

Output when run:
```console
The number of city in the list is 3.
The the third city in the list is Edinburgh.
The the third city in the list is Edinburgh.
['London', 'Edinburgh']
The the last two city in the list is London and Edinburgh.
```
<br>

### **Exercise 3:** Modifying a list

Lists in Python can be changed after they are created. This includes updating an item, adding new ones, or removing items.

### Changing an Item

Use the index to replace a value:

```python
fruits = ["apple", "banana", "cherry"]
fruits[1] = "orange"   # Now the list is ["apple", "orange", "cherry"]
```

**Adding Items**
Use `.append()` to add to the end of the list:

```python
fruits.append("mango")   # ["apple", "orange", "cherry", "mango"]

```

Use `.insert()` to add at a specific position:

```python
fruits.insert(1, "kiwi")  # ["apple", "kiwi", "orange", "cherry", "mango"]

```

**Removing Items**
Use `.remove()` to delete by value:

```python
fruits.remove("orange")  # ["apple", "kiwi", "cherry", "mango"]

```

Use `del` or `.pop()` to delete by position:

```python
del fruits[0]      # Removes "apple"
fruits.pop()       # Removes the last item

```


Lists are flexible and allow many changes without needing to create a new list.

<br>

**<u>Task: </u>** Add the item "Manchester" to the end of the `city_list` list. Then change the second item in the `city_list` list to "Birmingham".

```python
# Adding Machester to the end of the list
city_list.append("Manchester")
print(f"The updated city list is {city_list}.")

# Changing the second item in the list to Birmingham
city_list[1] = "Birmingham"
print(f"The updated city list is {city_list}.")
```

Output when run:
```console
The updated city list is ['Glasgow', 'London', 'Edinburgh', 'Manchester'].    
The updated city list is ['Glasgow', 'Birmingham', 'Edinburgh', 'Manchester'].
```
<br>

### **Exercise 4:** Summary Task

Need help working with lists? Checkout the documentation here: https://www.w3schools.com/python/python_lists.asp


**<u>Task: </u>** Task Create, Access and Modify Lists:
    
    • Write Python code to create a list named colours containing the names of three colours as strings.

    • Print the entire list.

    • Access the second element of the colours list and print it.

    • Modify the first element of the list to a new colour of your choice.

    • Print the modified list.

    • Check and print the length of the colours list using the len() method. This is similar to using the similar to using the type() method from before.

    • Use a conditional to check if "red" is in the colours list. If yes, print that “Red is in the list”.

    • Use slicing to create a new list named selected_colours containing the second and third elements from the colours list.

    • Print the selected_colours list

<br>

```python
# Creating a list named colours
colours = ["red", "green", "red"]

# Printing the entire list
print(f"The colour's list is {colours}.")

# Accessing the second element of the colours list
second_colour = colours[1]

# Printing the second element
print(f"The second colour in the list is {secound_colour}.")

# Modifying the first element of the list to a new colour
colours[0] = "purple"

# Printing the modified list
print(f"The updated colours list is {colours}.")

# Checking the length of the colours list
colours_length = len(colours)

# Printing the length of the colours list
print(f"The number of colours in the list is {colours_length}")

# Checking if "red" is in the colours list
if "red" in colours:
    print("Red is in the list.")
else: 
    print("Red is not in the list.")

# Slicing to create a new list named selected_colours
selected_colours = colours[1:3]

# Printing the selected_colours list
print(f"The selected colours list is {selected_colours}.")
```

Output when run:
```console
The colours list is ['red', 'green', 'red'].
The second colour in the list is green.
The updated colours list is ['purple', 'green', 'red'].
The number of colours in the list is 3
Red is in the list.
The selected colours list is ['green', 'red'].
```

<br>

## III. PYTHON LOOPS

Loops in Python are used to repeat a block of code multiple times. They help in performing tasks efficiently, especially when working with lists or repeating actions based on conditions.

Python has two main types of loops:

- `for loop` – used to iterate over a sequence (like a list, string, or range).

- `while loop` – keeps running as long as a condition is True.

To read more on loops click on the following links

- https://www.w3schools.com/python/python_while_loops.asp
- https://www.w3schools.com/python/python_for_loops.asp

<br>


### **Exercise 1:** While Loops


A `while` loop keeps running as long as a given condition is true. It checks the condition before each run.

### Example

```python
i = 0

while i < 5:
    print(i)
    i += 1
```

In this example:

- The loop starts with `i = 0`

- It runs while `i < 5` is true

- `i += `1 increases the value of i each time

- The loop prints numbers from `0 to 4`


The `+=` operator is a shortcut for:

```python
i = i + 1
```

more of the shortcut is seen here: https://www.w3schools.com/python/python_operators.asp/


**<u>Note: </u>** If the condition never becomes false, the loop will run forever. This is called an infinite loop.

To stop a program stuck in an infinite loop:

- Press Ctrl + C in the terminal

- Or click the stop button in VSCode



### **Exercise 2:** For Loops

A `for` loop is used to go through each item in a list (or any sequence) one by one.

### Example

```python
animals = ["dog", "cat", "rabbit"]

for animal in animals:
    print(animal)
```

In the loop:

- The variable `animal` takes each value in the list, one at a time

- The loop runs once for every item

- On each run, it prints the current item

The loop will stop automatically when it reaches the end of the list.

<u>**Note:**</u> The variable name inside the loop can be anything, but using a name related to the list helps make the code easier to read.

<br>

<u>**Task:** </u> Create a for loop that prints each item in the city_list list.

```python
print("The list contains the following city")
for city in city_list:
    print(city) # This will print each city in the city_list {Glasgow, Birmingham, Edinburgh, Manchester}
```

Output when run:
```console
The list contains the following city
Glasgow
Birmingham
Edinburgh
Manchester
```

<br>

### **Exercise 3:** Loop Keywords: Range, break and continue

These keywords are commonly used with loops to control how they run.

---

### `range()`

Used to loop a set number of times. Often used with `for` loops.

```python
for i in range(5):
    print(i)
```

This will print numbers from 0 to 4.

**`break`**
Stops the loop immediately, even if the condition is still true.

```python
for i in range(10):
    if i == 5:
        break
    print(i)

```

This prints numbers from 0 to 4, then stops.


<u>**Task:** </u>Modify the above code to print the numbers 0 through 4, but stop the loop when i is equal to 3.

```python
for i in range(5):
    if i ==3:
        break
    print(i) # This will print 0, 1, 2
```

Output when run:
```console
0
1
2
```

<br>

**`continue`**
Skips the current loop run and moves to the next one.

```python
for i in range(5):
    if i == 2:
        continue
    print(i)

```

This will print 0, 1, 3, 4 — it skips 2.

These keywords help control how and when loops run or stop.


```python
# Assuming we want to continue counting from 0 to 4, but skip the number 3.
for i in range(5):
    if i == 3:
        continue
    print(i) # This will print 0, 1, 2, 4
```
Output when run:
```console
0
1
2
4
```

<br>

### **Exercise 4:** Summary Tasks
**Even Numbers**
    
    1. Create a list called numbers which contains the integers from 1 to 10.

    2. Use a for loop to iterate through the list and only print the even numbers. (Hint: use the modulo % operator)

<br>

```python
# 1. Creating a list called numbers which contains the integers from 1 to 10

numbers = list(range(1, 11)) # This will create a range object from 1 to 10
print(f"The numbers in the list are {numbers}")

# 2. Using a for loop to iterate through the list and only print the even numbers
print("The even numbers in the list between 1 and 10 are:")
for i in numbers:
    if i % 2 == 0:
        print (i) # This will print 2, 4, 6, 8, 10
```

Output when run:
```console
The numbers in the list are [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
The even numbers in the list between 1 and 10 are:
2
4
6
8
10
```

<br>

**Sum of Squares**
    
    1. Create a variable sum_of_squares and initialize it to 0.

    2. Use a for loop to iterate through the numbers from 1 to 5 (inclusive) using the range() function.

    3. Add the square of each number to sum_of_squares.

    4. Print the final value of sum_of_squares. (Hint: if you do it correctly, the result should be 55)

<br>

```python
# 1. Creating a variable sum_of_squares and initializing it to 0
sum_of_squares = 0

# 2. Using a for loop to iterate through the numbers from 1 to 5 (inclusive) using the range() function
print ("The current number is:")
for i in range(1, 6):
    print(i) # This will print 1, 2, 3, 4, 5

# 3. Adding the square of each number to sum_of_squares
    sum_of_squares += i**2 # This will add the square of each number to sum_of_squares

# 4. Printing the final value of sum_of_squares
print(f"The sum of squares from 1 to 5 is {sum_of_squares}.") # This will print "The sum of squares from 1 to 5 is 55"
```

Output when run:
```console
The current number is:
1
2
3
4
5
The sum of squares from 1 to 5 is 55.
```
<br>

**Countdown:**
    
    1. Create a variable countdown and initialize it to 10.

    2. Use a while loop to print a countdown from the value of countdown to 1.

    3. After the countdown, print "Liftoff!"

<br>

```python
# 1. Creating a variable countdown and initializing it to 10
print("Let the countdown begin!")
countdown = 10

# 2. Using a while loop to print a countdown from the value of countdown to 1
while countdown > 0:
    print(countdown) # This will print the countdown from 10 to 1
    countdown -= 1 # This will decrement the countdown by 1 each time the loop runs

# 3. After the countdown, print "Liftoff!"
print("Liftoff!") # This will print "Liftoff!"
```

Output when run:
```console
Let the countdown begin!
10
9
8
7
6
5
4
3
2
1
Liftoff!
```

<br>

## 4. Obtaining User Input
The user, in python, can be asked to type something by using the `input()` function. This lets your program interact with the person using it. 

More information on the `input()` function can be found here: https://www.w3schools.com/python/ref_func_input.asp

Example: Entering a basic string

```python
user_input = input("Enter something: ")
print("You entered:", user_input)

```

Example: Entering a number

```python
age = input("How old are you? ")
# Convert the age to an integer
age = int(age)
next_year_age = age + 1
print("Next year, you'll be", next_year_age, "years old.")

```

<br>

**Task: User Input and Conditional Statements**
    
    Write a code that takes the user's age as input. If the age is less than 18, print "You are a minor." If the age is between 18 and 65 (inclusive), print "You are an adult." If the age is greater than 65, print "You are a senior citizen."

<br>

```python
# Taking the user's age as input
users_age = input("Please enter your age: ")
users_age = int(users_age)  # Converting the input to an integer

# Using conditional statements to check the user's age
if users_age < 18:
    print("You are a minor.")
elif (users_age >= 18 and users_age <= 65):
    print("You are an adult.")
elif users_age > 65:
    print("You are a senior citizen.") 
```

Output when run:
```console
Please enter your age: 35
You are an adult.
```
```console
Please enter your age: 16
You are a minor.
```
```console
Please enter your age: 70
You are a senior citizen.
```

<br>

**Temperature Converter**
    
    Modify the temperature converter from last’s week lab class to also take a user input. The user should be able to enter a value in degrees Celsius and your converter should convert this to Fahrenheit and Kelvin.
    As an extra task, (if you are finished before the class is over or want to practice a bit more Python) you should allow the user of the program to enter what temperature they want to convert (C, K or F) and then print out the conversions. Use conditionals for this. 

<br>

**Last week temperature converter task**
    
    The user stores the Celsius value as a number in a variable called celsius_input
    - The Celsius value then gets converted to Fahrenheit and stored in a variable called degree_f
    - The Celsius value then gets converted to Kelvin and stored in a variable called degree_k
    (Note: Use the internet to find out the formulas on how to convert C to K and F and implement that using Python operators).
    - Generate and print an output that follows the following format:

<br>

```python
choice = input("Do you to convert temperature from Celsius, Fahrenheit or Kelvin? (Y/N)").upper()
while choice == "Y":
    
    # Allow the user to select the temperature they want to convert

    user_temp_choice = input("Please enter the temperature you want to convert (C, K or F): ").upper()

    # Taking the user's input for the temperature
    if user_temp_choice == "C":
        celcius_input = float(input("Please enter the temperature in Celsius: "))

        # Converting Celsius to Fahrenheit
        degree_f = (celcius_input * 9/5) + 32

        # Converting Celsius to Kelvin
        degree_k = celcius_input + 273.15

        # Printing the output
        print(f"{celcius_input} degrees Celsius is equal to {degree_f} degrees Fahrenheit and {degree_k} Kelvin.")

        # Asking the user if they want to convert another temperature
        choice = input("Do you to convert temperature from Celsius, Fahrenheit or Kelvin? (Y/N)").upper()
        if choice == "N":
            print("Thank you for using the temperature converter. Goodbye!")
            break
    elif user_temp_choice == "F":
        fahrenheit_input = float(input("Please enter the temperature in Fahrenheit: "))
        # Converting Fahrenheit to Celsius
        degree_c = (fahrenheit_input - 32) * 5/9


        # Converting Fahrenheit to Kelvin
        degree_k = degree_c + 273.15
        
        print(f"{fahrenheit_input} degrees Fahrenheit is equal to {degree_c} degrees Celsius and {degree_k} Kelvin.")

        # Asking the user if they want to convert another temperature
        choice = input("Do you to convert temperature from Celsius, Fahrenheit or Kelvin? (Y/N)").upper()
        if choice == "N":
            print("Thank you for using the temperature converter. Goodbye!")
            break
    elif user_temp_choice == "K":
        kelvin_input = float(input("Please enter the temperature in Kelvin: "))
        # Converting Kelvin to Celsius
        degree_c = kelvin_input - 273.15

        # Converting Kelvin to Fahrenheit
        degree_f = (degree_c * 9/5) + 32
        
        print(f"{kelvin_input} Kelvin is equal to {degree_c} degrees Celsius and {degree_f} degrees Fahrenheit.")

        # Asking the user if they want to convert another temperature
        choice = input("Do you to convert temperature from Celsius, Fahrenheit or Kelvin? (Y/N)").upper()
        if choice == "N":
            print("Thank you for using the temperature converter. Goodbye!")
            break
    else: 
        print("Invalid input. Please enter C, F or K.")
```

Output when run:
```console
Do you to convert temperature from Celsius, Fahrenheit or Kelvin? (Y/N)Y

Please enter the temperature you want to convert (C, K or F): F

Please enter the temperature in Fahrenheit: 10
10.0 degrees Fahrenheit is equal to -12.222222222222221 degrees Celsius and 260.92777777777775 Kelvin.

Do you to convert temperature from Celsius, Fahrenheit or Kelvin? (Y/N)Y

Please enter the temperature you want to convert (C, K or F): C
Please enter the temperature in Celsius: 25

25.0 degrees Celsius is equal to 77.0 degrees Fahrenheit and 298.15 Kelvin.

Do you to convert temperature from Celsius, Fahrenheit or Kelvin? (Y/N)Y
Please enter the temperature you want to convert (C, K or F): K

Please enter the temperature in Kelvin: 35
35.0 Kelvin is equal to -238.14999999999998 degrees Celsius and -396.66999999999996 degrees Fahrenheit.

Do you to convert temperature from Celsius, Fahrenheit or Kelvin? (Y/N)N
Thank you for using the temperature converter. Goodbye!
```


---

<br>

## Conclusion

The focus of Week 2 is developing core programming skills using Python. We made comparisons using `conditional statements`; we worked with `lists`; we wrote `loops`; and handled using input. We further practiced these concepts with examples which include filtering even numbers from a list, calculating the sum of squares, and creating a countdown using a while loop.

We used the `input()` function to introduce User interaction. This allows programs to respond dynamically to user-provided data. This was demonstrated in tasks like age classification and temperature conversion, where conditional logic was used to produce meaningful output based on user input.

Indeed, we had a strong foundation through the series of exercises provided for writing interactive and logical Python programs, preparing for more advanced topics in future sessions.