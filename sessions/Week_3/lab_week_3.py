# WEEK 3

## 1. Functions and Scope

### Exercise 1: Functions in Python 

#### Task 1: Create a function called greet_friends. The function should take a list of names as a parameter and print a greeting for each name in the list. The greeting should be "Hello " followed by the name. For example, if the list contains the names "John", "Jane" and "Jack", the output should be as follows:

# Hello John!
# Hello Jane!
# Hello Jack!

# Note: You can use the for loop syntax to iterate over the list of names and use the following list as a starting point:


def greet_friends(friend_list):
    for name in friend_list:
        print (f"Hello {name}")


friend_list = ["John", "Jane", "Jack"]

greet_friends(friend_list)


#### Task 2: Task Tax Calculation: 
    # 1.Define a function called calculate_tax that takes two arguments: income and tax_rate. 
    # 2.Inside the function, calculate the tax amount by multiplying income by tax_rate. 
    # 3.Return the tax amount as the result. 
    # 4.Call the calculate_tax function with an income of 50,000£ and a tax rate of 0.2 and print the calculated tax. 
    # 5.Try using different incomes and tax rates in this function. 

def calculate_tax(income, tax_rate):
    tax_amount = income * tax_rate
    return tax_amount

calc_tax = calculate_tax(50000, 0.2)
print(f"The calculated tax is: {calc_tax}£")

# Task 3: Your goal for this task is to write a function called compound_interest() that calculates the total amount of money earned by the investment every year. Here are the specifications: 
          # The function should have three parameters: principal, duration and interest_rate.
          # The function should print the total amount of money earned by the investment every year. 
          # If the interest rate is smaller than 0 or larger than 1 the function should print out a message that says "Please enter a decimal number between 0 and 1" and return None. 
          # If the duration is less than 0 the function should print out a message that says "Please enter a positive number of years" and return None. 
          # The function should use a for loop to calculate the amount of money earned by the investment every year (Hint: use the range function and keep in mind that this starts at 0).  The format of the output should be: "The total amount of money earned by the investment in year Y is X £" where X is the total amount of money earned by the investment and Y the year. 
          # The function should return the final investment value as an integer using the int() function 
          # The formula to calculate the total amount of money earned by the investment for each year is given by:  total_for_the_year = principal * (1 + interest_rate) ** year
          # You can test whether this function works by calling it like this: compound_interest(1000, 5, 0.03) and it should return £1159 for the result in year 5. 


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

## 2. Optional: Assertions and Errors

# Exercise 6: Assertions 
# Task - Using Assertions: assert that the compound_interest function returns the expected value for the given input.
assert compound_interest(1000, 5, 0.03)["yearly_amount"] == 1159

# Exercise 7: Identifying and Fixing Common Errors 

# Task - Fixing Errors: Copy and paste the following code snippets into your code one by one. Run each and then find and fix the error.  

# 1. Fix the syntax error in the code below so it prints "Hello, World!" 
# pritn("Hello, World!") 

print("Hello World!")

# Name Error: 
# Correct the name error by defining the missing variable to print "My favorite color is Blue." 
# print("My favorite color is", favorite_color) 

favorite_color = "Blue"
print("My favorite color is", favorite_color)

# Value Error: 
# Fix the value error by changing the string to an integer so the sum is correctly calculated and printed. 
# number1 = "5" 
# number2 = 3 
# result = number1 + number2 
# print("The sum is:", result) 

number1 = 5
number2 = 3
result = number1 + number2
print("The sum is:", result)

# Index Error: 
# Correct the index error by accessing the second element (index 1) of the list and printing it. 
# fruits = ["apple", "banana", "cherry"] 
# print(fruits[3]) 

fruits = ["apple", "banana", "cherry"]
print(fruits[2])  # Accessing the third element (index 2) of the list 

# Indentation Error: 
# Fix the indentation error so the code correctly prints "Good morning!" when the time is before 12:00. 
# time = 11 
# if time < 12: 
# print("Good morning!")  

time = 11
if time < 12:
    print("Good morning!")  # Corrected indentation to ensure the print statement is inside the if block

:[Week 3]()