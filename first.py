# # -----------------------------------------LECTURE 1-----------------------------------------
# # print("hello world","hihihih",23)
# name = "tahir" #string
# age = 23  #int
# hight = 5.6 # float
# # print ("my name is ",name,"my age is",age,"and my hight is",hight)
# # print(type(hight)) 
# # print(type(name)) 
# # print(type(age))

# # data types
# # In Python, there are several built-in data types that you can use to store different kinds of data. Here are some of the most common ones:
# # 1. String: A sequence of characters enclosed in quotes (single or double).
# # 2. Integer: A whole number without decimal places.
# # 3. Float: A number with decimal places.
# # 4. Boolean: A value that can be either True or False.
# # 5. List: A collection of items in a specific order.
# # 6. Tuple: A collection of items that cannot be changed once created.
# # 7. Dictionary: A collection of key-value pairs.
# # 8. Set: A collection of unique items.
# # 9. None: A special type that represents the absence of a value.

# # sum 

# a=10
# b=20
# sum = a + b
# # print("The sum of", a, "and", b, "is", sum)

# # opraters 
# # Arithmetic Operators: +, -, *, /, //, %, **
# a = 10
# b = 20
# # print("Addition:", a + b)
# # print("Subtraction:", a - b)  
# # print("Multiplication:", a * b)
# # print("Division:", a / b)
# # print("Floor Division:", a // b)
# # print("Modulus:", a % b) #  reminder
# # print("Exponentiation:", a ** b) # a^b

#  #comparision  Operators: ==, !=, >, <, >=, <=
# a = 10
# b = 20
# # print("Equal:", a == b)  # False        
# # print("Not Equal:", a != b)  # True
# # print("Greater than:", a > b)  # False
# # print("Less than:", a < b)  # True
# # print("Greater than or equal to:", a >= b)  # False
# # print("Less than or equal to:", a <= b)  # True
# # Logical Operators: and, or, not
# a = True
# b = False
# # print("And:", a and b)  # False
# # print("Or:", a or b)  # True
# # print("Not:", not a)  # False
# # Assignment Operators: =, +=, -=, *=, /=, //=, %=, **=
# a = 10
# b = 20  
# # print("Assignment:", a = b)  # 20
# # print("Addition Assignment:", a += b)  # 30
# # print("Subtraction Assignment:", a -= b)  # -10
# # print("Multiplication Assignment:", a *= b)  # 200
# # print("Division Assignment:", a /= b)  # 10.0
# # print("Floor Division Assignment:", a //= b)  # 0
# # print("Modulus Assignment:", a %= b)  # 10
# # print("Exponentiation Assignment:", a **= b)  # 10000000000000000000000000000

# # type convertion 
# # Type Conversion: Converting one data type to another
# # type conversion is the process of converting one data type to another. In Python, you can use built-in functions to convert between different data types. Here are some common type conversions:


# a = 10  # Integer
# b = 20.5  # Float
# c = "30"  # String
# # Convert Integer to Float
# float_a = float(a)
# # Convert Float to Integer
# int_b = int(b)
# # Convert String to Integer
# int_c = int(c)
# # Convert Integer to String
# str_a = str(a)
# # Convert Float to String

# # input in python
# # input() function is used to take input from the user. It returns the input as a string.
# # user_input = input("Enter something: ")
# # print("You entered:", user_input) 
# # To convert the input to a specific data type, you can use type conversion functions like int(), float(), etc.
# # user = input("Enter a name: ")
# # age = input("Enter your age: ")
# # print("Your number is:", user)
# # print("Your age is:", age)


# # practice setion 

# # num1 = int(input("Enter first number: "))   
# # num2 = int(input("Enter second number: "))
# # sum = num1 + num2
# # print("The sum of", num1, "and", num2, "is", sum)
# # --------------------------------Lecture 2 -------------------------------
# # -----------------------------------String----------------------------------
# str1 = "Hello World"

# escape_sequence = "Hello, \"World\"!"  # Using escape sequences

# # Connection
# str2 = "Python"
# str3 = "Programming"
# sum = str2 + " " + str3  # Concatenation
# # print("Concatenated String:", sum)

# length = len(str1)  # Length of the string
# # print("Length of str1:", length)
# # index 
# # Accessing characters in a string using indexing
# # print("First character:", str1[0])  # 'H'
# # print("Last character:", str1[-1])  # '!'
# # Slicing
# # Slicing a string to get a substring

# substring = str1[0:5]  # 'Hello'
# # print("Substring:", substring)
# # Reversing a string using slicing
# reversed_str = str1[::-1]  # '!dlroW ,olleH'
# # print("Reversed String:", reversed_str)
# # string function
# # Converting to uppercase and lowercase
# upper_str = str1.upper()  # 'HELLO, WORLD!'     
# lower_str = str1.lower()  # 'hello, world!'
# # print("Uppercase:", upper_str)
# # print("Lowercase:", lower_str)
# # Finding the index of a substring
# index = str1.index("World")  # 7
# # print("Index of 'World':", index)
# # Replacing a substring
# replaced_str = str1.replace("World", "Python")  # 'Hello, Python!'
# # print("Replaced String:", replaced_str)
# # Splitting a string into a list
# split_str = str1.split(", ")  # ['Hello', 'World!']
# # print("Split String:", split_str)
# # Joining a list of strings into a single string
# joined_str = " ".join(split_str)  # 'Hello World!'
# # print("Joined String:", joined_str)
# # Checking if a string starts or ends with a specific substring
# starts_with = str1.startswith("Hello")  # True
# ends_with = str1.endswith("!")  # True
# # print("Starts with 'Hello':", starts_with)
# # print("Ends with '!':", ends_with)
# # Checking if a string contains only digits or alphabetic characters
# is_digit = str1.isdigit()  # False
# is_alpha = str1.isalpha()  # False
# # print("Is digit:", is_digit)
# # print("Is alphabetic:", is_alpha) 
# find = str1.find("World")  # 7
# # print("Find 'World':", find)
# # Counting occurrences of a substring
# count = str1.count("o")  # 2    
# # print("Count of 'o':", count)


# # name =input("Enter your name: ")
# # print(len(name))
# occurence = "hiuhihihihihihiihi"
# # print("The number of occurence of 'h' in the string is:", occurence.count("h"))


# # -----------------------------------conditional statements----------------------------------
# # Conditional Statements: if, elif, else

# # if():
# #     print("Condition is True")
# # elif():
# #     print("Condition is False")
# # else:
# #     print("Condition is False")

# # Example of conditional statements
# # age = int(input("Enter your age: "))
# # if age < 18:    
# #     print("You are a minor.")                   
# # elif age < 65:
# #     print("You are an adult.")  
# # else:
# #     print("You are a senior citizen.")
# # Nested if statements
# # if age < 18:
# #     print("You are a minor.")
# #     if age < 13:
# #         print("You are a child.")
# #     else:
# #         print("You are a teenager.")    


# # -------------------------------------------------Lecture3-----------------------------------------------
# # ---------------------------------------------------List---------------------------------------------------
# # List: A collection of items in a specific order
# # Creating a list
# # list = [1, 2, 3, 4, 5]  # List of integers
# # print("List:", list)
# # Accessing elements in a list using indexing
# # print("First element:", list[0])  # 1
# # print("Last element:", list[-1])  # 5
# student = ["tahir", 23, 5.6, True]  # List with mixed data types
# # print("Student List:", student)
# student[0] = "Ali"  # Modifying an element in the list
# # print("Modified Student List:", student)
# # Slicing a list to get a sublist
# # sublist = list[1:4]  # [2, 3, 4
# # print("Sublist:", sublist)
# # Reversing a list
# # reversed = list[::-1]  # [5, 4, 3, 2, 1]
# # print("Reversed List:", reversed)
# # methods  "append", "extend", "insert", "remove", "pop", "clear", "index", "count", "sort", "reverse"
# # Adding an element to the end of the list
# # list.append(6)  # [1, 2, 3, 4,  5, 6]
# # print("List after append:", list)
# sort = [5, 2, 9, 1, 5, 6]
# # Sorting the list in ascending order   
# sort.sort()  # [1, 2, 5, 5, 6, 9]
# # print("Sorted List:", sort)
# sort.sort(reverse=True)  # [9, 6, 5, 5, 2, 1]
# # print("Sorted List in Descending Order:", sort)
# reverse= [1, 2, 3, 4, 5]
# # Reversing the list    
# reverse.reverse()  # [5, 4, 3, 2, 1]
# # print("Reversed List:", reverse)  
# insert = [1, 2, 3, 4, 5]
# # Inserting an element at a specific index  
# insert.insert(2, 10)  # [1, 2, 10, 3, 4, 5]
# # print("List after insert:", insert)   
# remove = [1, 2, 3, 4, 5]
# # Removing an element from the list 
# remove.remove(3)  # [1, 2, 4, 5]
# # print("List after remove:", remove)   
# # Popping an element from the list
# pop = [1, 2, 3, 4, 5]   
# pop.pop(1)  # Removes and returns the last element (5)
# # print("List after pop:", pop)  # [1, 2, 3, 4]
# # Clearing the list
# clear = [1, 2, 3, 4, 5] 
# clear.clear()  # []
# # print("List after clear:", clear)  # []
# # Finding the index of an element in the list   
# index = [1, 2, 3, 4, 5]
# # print("Index of 3:", index.index(3))  # 2

# # ----------------------------------------------------------Tuples------------------------------------------------------
# # Tuple: A collection of items that cannot be changed once created
# # Creating a tuple
# tuple = (1, 2, 3, 4, 5)
# # print("Tuple:", tuple)
# # Accessing elements in a tuple using indexing
# # print("First element:", tuple[0])  # 1
# # print("Last element:", tuple[-1])  # 5
# # Slicing a tuple to get a subtuple
# subtuple = tuple[1:4]  # (2, 3, 4)
# # print("Subtuple:", subtuple)
# # Reversing a tuple
# reversed_tuple = tuple[::-1]  # (5, 4, 3, 2, 1)
# # print("Reversed Tuple:", reversed_tuple)
# # methods "count", "index"
# # Counting occurrences of an element in a tuple
# count_tuple = (1, 2, 3, 4, 5, 1)
# # print("Count of 1:", count_tuple.count(1))  # 2
# # Finding the index of an element in a tuple
# index_tuple = (1, 2, 3, 4, 5)
# # print("Index of 3:", index_tuple.index(3))  # 2
# # Converting a tuple to a list
# # tuple_to_list = list(tuple)  # [1, 2, 3, 4, 5]
# # print("Tuple to List:", tuple_to_list)
# # Converting a list to a tuple
# # list_to_tuple = tuple([1, 2, 3, 4, 5])  # (1, 2, 3, 4, 5)
# # print("List to Tuple:", list_to_tuple)

# # ----------------------------------------------------Lecture 4---------------------------------------------------
# # 
# # ---------------------------------------------------Dictionary---------------------------------------------------       
# # Dictionary: A collection of key-value pairs
# # Creating a dictionary
# dic = {
#     "name": "Tahir",
#     "age": 23,
#     "height": 5.6
# }
# # print("Dictionary:", dict)
# # Accessing values in a dictionary using keys
# # print("Name:", dic["name"])  # 'Tahir'
# # print("Age:", dict["age"])  # 23  
# # print("Height:", dict["height"])  # 5.6
# nested_dic= {
#     "student1": {   
#         "name": "Tahir",
#         "age": 23,
#         "height": 5.6
#     },
#     "student2": {
#         "name": "Ali",
#         "age": 22,
#         "height": 5.8
#     }}
# # print("Nested Dictionary:", nested_dict)
# # Accessing values in a nested dictionary
# # print("Student1 Name:", nested_dic["student1"]["name"])  # 'Tahir

# # print(dic.keys())  # Returns a list of keys
# # print(dic.values())  # Returns a list of values
# # print(dic.items())  # Returns a list of key-value pairs
# # print(dic.get("name"))  # 'Tahir' (using get method)
# dic.update({"weight": 70})  # Adding a new key-value pair
# # print("Updated Dictionary:", dic)  # {'name': 'Tahir', 'age':  23, 'height': 5.6, 'weight': 70}
# dic.pop("age")  # Removing a key-value pair
# # print("Dictionary after pop:", dic)  # {'name': 'Tahir', 'height': 5.6, 'weight': 70}
# dic.clear()  # Clearing the dictionary
# # print("Dictionary after clear:", dic)  # {}
# # Converting a dictionary to a list of tuples
# dict_to_list = list(nested_dic.items())  # [('student1', {'name': 'Tahir', 'age': 23, 'height': 5.6}), ('student2', {'name': 'Ali', 'age': 22, 'height': 5.8})]
# # print("Dictionary to List:", dict_to_list)  
# # Converting a list of tuples to a dictionary
# list_to_dict = dict(dict_to_list)  # {'student1': {'name': 'Tahir', 'age': 23, 'height': 5.6}, 'student2': {'name': 'Ali', 'age': 22, 'height': 5.8}}
# # print("List to Dictionary:", list_to_dict)  # {'student1': {'name': 'Tahir', 'age': 23, 'height': 5.6}, 'student2': {'name': 'Ali', 'age': 22, 'height': 5.8}}  
# # ---------------------------------------------------Set---------------------------------------------------
# # Set: A collection of unique items
# # Creating a set        
# set1 = {1, 2, 3, 4, 5}
# # print("Set:", set1)
# # Accessing elements in a set (sets are unordered, so indexing is not possible)
# # print("Set contains 3:", 3 in set1)  # True
# # Adding an element to a set
# set1.add(6)  # {1, 2, 3, 4, 5, 6}
# # print("Set after add:", set1)  # {1, 2,   3, 4, 5, 6}
# # Removing an element from a set        
# set1.remove(3)  # {1, 2, 4, 5, 6}
# # print("Set after remove:", set1)  # {1, 2, 4, 5, 6}
# # Discarding an element from a set (does not raise an error if the element is   not found)
# set1.discard(7)  # {1, 2, 4,    5, 6} (no error)
# # print("Set after discard:", set1)  # {1, 2,       4, 5, 6}
# # Popping an element from a set (removes and returns an arbitrary element)
# popped_element = set1.pop()  # Removes and returns an arbitrary element
# # print("Popped Element:", popped_element)  # e.g., 1
# # print("Set after pop:", set1)  # {2, 4, 5, 6} (the popped element is removed)
# # Clearing a set
# set1.clear()  # {}  
# # print("Set after clear:", set1)  # {}
# # Union of two sets
# set2 = {4, 5, 6, 7, 8}
# set_union = set1.union(set2)  # {4, 5, 6, 7, 8}
# # print("Union of sets:", set_union)  # {4, 5, 6, 7, 8}
# # Intersection of two sets
# set_intersection = set1.intersection(set2)  # {4, 5, 6}
# # print("Intersection of sets:", set_intersection)  # {4, 5, 6}
# # Difference of two sets    
# set_difference = set1.difference(set2)  # {1, 2, 3}
# # print("Difference of sets:", set_difference)  # {1, 2, 3}


# # ---------------------------------------------------------Lecture 5---------------------------------------------------

# # ---------------------------------------------------Loops-------------------------------------------------------------

# # Loops: for, while
# # For Loop: Iterating over a sequence (list, tuple, string, etc.)
# count = 0
# # while count <= 10:
#     # if count % 2 == 0:
#         # print("Even number:", count)
#     # count += 1



# # for loops 
# # lis = [1, 2, 3, 4, 5]
# # for i in lis:
# #     print(i) 

# # # Using range() function to generate a sequence of numbers
# # for i in range(0, 11):  # Generates numbers from 1 to 10
# #     print(i)

# # Using range() with a step value
# # for i in range(0,101):  # Generates even numbers from 0 to 10
# #     print(i)

# # for i in range(100,1,-1):  # Generates even numbers from 0 to 10
# #     print(i)

# for i in range(11):
#     pass  # Placeholder for future code

# n=1550
# sum = 1
# i=1
# # for i in range(1, n + 1):
# #     sum +=i
# # print( sum)
# # while i <= n:
# #     sum += i
# #     i += 1  
# # print("The sum of first", n, "natural numbers is:", sum)    
# for i in range(1, n + 1):
#     sum*= i
# # print("The factorial of", n, "is:", sum)  # Output: 120

# # --------------------------------------------------Lecture 6 --------------------------------------------------
# # ---------------------------------------------------Functions---------------------------------------------------
# # Functions: A block of reusable code that performs a specific task
# # Defining a function

# a=5
# b=10
# def calsum(a,b):
#     sum = a + b
#     print("The sum of", a, "and", b, "is:", sum)

#     return sum

# calsum(10,7)
# calsum(20,30)

# # Function with parameters and return value
# def add_numbers(x, y):  
#     return x + y
# # Calling the function
# result = add_numbers(5, 10)  # 15
# # print("Result of addition:", result)
# def avreage(a, b, c):
#     return (a + b + c) / 3

# # Calling the function
# avg = avreage(10, 20, 30)  # 20.    
# # print("Average:", avg)
# # Function with default parameters
# def greet(name="Guest"):    
#     print("Hello,", name)
# # Calling the function with and without arguments
# greet("Tahir")  # Hello, Tahir
# greet()  # Hello, Guest


# # Function with variable number of arguments
# # def print_numbers(*args):   
# #     for num in args:
# #         print(num)
# # # Calling the function with different number of arguments
# # # print_numbers(1, 2, 3)  # Prints 1, 2, 3
# # # print_numbers(4, 5, 6, 7, 8)
# # # Function with keyword arguments
# # def print_info(**kwargs):
# #     for key, value in kwargs.items():
# #         print(key + ":", value)
# #  -----------------------------------------------Recursion--------------------
# # Recursion: A function that calls itself

# # def show(n):
# #     if(n == 0):
# #         return
# #     print(n)
# #     show(n - 1)
# # show(5)  # Output: 0, 1, 2, 3, 4    
# # def factorial(n):
# #     if n == 0 or n == 1:
# #         return 1
# #     else:
# #         return n * factorial(n - 1)

# # # Calling the recursive function
# # result = factorial(999)  # 120
# # print("Factorial of 5:", result)  # Output: 120    

# # ------------------------------------------------Calculate----------------------------------------------------
# # Calculate: A function that performs a calculation
# def add(x, y):
#     return x + y

# def subtract(x, y):
#     return x - y

# def multiply(x, y):
#     return x * y

# def divide(x, y):
#     if y == 0:
#         return "Error: Cannot divide by zero"
#     return x / y

# print("Select Operation:")
# print("1. Add")
# print("2. Subtract")
# print("3. Multiply")
# print("4. Divide")

# choice = input("Enter choice (1/2/3/4): ")

# if choice in ('1', '2', '3', '4'):
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))

#     if choice == '1':
#         print("Result:", add(num1, num2))
#     elif choice == '2':
#         print("Result:", subtract(num1, num2))
#     elif choice == '3':
#         print("Result:", multiply(num1, num2))
#     elif choice == '4':
#         print("Result:", divide(num1, num2))
# else:
#     print("Invalid input")
# # ----------------------------------------------------Todo---------------------------------------------------


# tasks = []

# def show_tasks():
#     if not tasks:
#         print("\nNo tasks yet.\n")
#     else:
#         print("\nYour To-Do List:")
#         for i, task in enumerate(tasks, start=1):
#             print(f"{i}. {task}")
#         print()

# def add_task():
#     task = input("Enter a new task: ")
#     tasks.append(task)
#     print("Task added.\n")

# def delete_task():
#     show_tasks()
#     try:
#         index = int(input("Enter the task number to delete: "))
#         if 1 <= index <= len(tasks):
#             removed = tasks.pop(index - 1)
#             print(f"Task '{removed}' deleted.\n")
#         else:
#             print("Invalid task number.\n")
#     except ValueError:
#         print("Please enter a valid number.\n")

# def main():
#     while True:
#         print("=== To-Do List Menu ===")
#         print("1. Show Tasks")
#         print("2. Add Task")
#         print("3. Delete Task")
#         print("4. Exit")

#         choice = input("Choose an option (1-4): ")
#         if choice == '1':
#             show_tasks()
#         elif choice == '2':
#             add_task()
#         elif choice == '3':
#             delete_task()
#         elif choice == '4':
#             print("Goodbye!")
#             break
#         else:
#             print("Invalid choice. Please try again.\n")

# main()









# print("hello python")
# print("hello python")

# print("hello python")
# print("hello python")
# print("hello python")
# print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# # print("hello python")
# i=1
# for i in range(50):
#     print("hello anas")
# print("hello anas")
# print("hello anas")
# print("hello anas")
# print("hello anas")
# for i in range(20):
#         put_beeper()
        
#      move()
# for i in range(24):
#         put_beeper()
#   move()
# -----------------------------------------------------------------BIG O NOTATION----------------------------------------------------------

def get_squre_of_numbers(numbers):
    squre_numbers = []
    for number in numbers:
        squre_numbers.append(number * number)
    return squre_numbers


numbsers = [1, 2, 3, 4, 5,6, 7, 8, 9, 10,11, 12, 13, 14, 15, 16, 17, 18, 19, 20,21, 22, 23, 24, 25,26, 27, 28, 29, 30,31
            ,41, 42, 43, 44, 45,46, 47, 48, 49, 50,51, 52, 53, 54, 55,56, 57, 58, 59, 60,61, 62, 63, 64, 65,66, 67, 68, 69, 70,71, 72, 73, 74, 75,76, 77, 78, 79, 80,81, 82, 83, 84, 85,86, 87, 88, 89, 90,91, 92, 93, 94, 95,96, 97, 98, 99, 100,4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361, 400, 441, 484, 529, 576, 625, 676, 729, 784, 841, 900, 961, 1681, 1764, 1849, 1936, 2025, 2116, 2209, 2304, 2401, 2500, 2601, 2704, 2809, 2916, 3025, 3136, 3249, 3364, 3481, 3600, 3721, 3844, 3969, 4096, 4225, 4356, 4489, 4624, 4761, 4900, 5041, 5184, 5329, 5476, 5625, 5776, 5929, 6084, 6241, 6400, 6561, 6724, 6889, 7056, 7225, 7396, 7569, 7744, 7921, 8100, 8281, 8464, 8649, 8836, 9025, 9216, 9409, 9604, 9801, 10000, 5776, 5929, 6084, 6241, 6400, 6561, 6724, 6889, 7056, 7225, 7396, 7569, 7744, 7921, 8100, 8281, 8464, 8649, 8836, 9025, 9216, 9409, 9604, 9801, 10000, 16, 81, 256, 625, 1296, 2401, 4096, 6561, 10000, 14641, 20736, 28561, 38416, 50625, 65536, 83521, 104976, 130321, 160000, 194481, 234256, 279841, 331776, 390625, 456976, 531441, 614656, 707281, 810000, 923521, 2825761, 3111696, 3418801, 3748096, 4100625, 4477456, 4879681, 5308416, 5764801, 6250000, 6765201, 7311616, 7890481, 8503056, 9150625, 9834496, 10556001, 11316496, 12117361, 12960000, 13845841, 14776336, 15752961, 16777216, 17850625, 18974736, 20151121, 21381376, 22667121, 24010000, 25411681, 26873856, 28398241, 29986576, 31640625, 33362176, 35153041, 37015056, 38950081, 40960000, 43046721, 45212176, 47458321, 49787136, 52200625, 54700816, 57289761, 59969536, 62742241, 65610000, 68574961, 71639296, 74805201, 78074896, 81450625, 84934656, 88529281, 92236816, 96059601, 100000000]


squre_numbers = get_squre_of_numbers(numbsers)
print(squre_numbers)
        
