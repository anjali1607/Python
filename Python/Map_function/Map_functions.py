
# The `map()` function in Python applies a given function to every item in an iterable.
#  It's often used with `lambda` functions for concise, one-line transformations.
# ### Basic Syntax and Example
# The basic syntax is `map(function, iterable)`. It returns a **map object**, which is a lazy iterator.
# To see the results, you typically convert it to a `list` or another iterable.
# #### 1\. Squaring Numbers
# This is a classic example of how `map()` can replace a `for` loop.


# Using a function
def square(number):
    return number ** 2

numbers = [1, 2, 3, 4]
squared_numbers = map(square, numbers)

print(list(squared_numbers))
# Output: [1, 4, 9, 16]

# Using a lambda function for a more concise approach
numbers = [1, 2, 3, 4]
squared_numbers_lambda = map(lambda x: x ** 2, numbers)

print(list(squared_numbers_lambda))
# Output: [1, 4, 9, 16]

##################################################################################################################################################


# ### Mapping with Multiple Iterables

# `map()` can take multiple iterables. In this case, the function must accept the same number of arguments as the number of iterables provided.
# It processes items from each iterable in parallel.
# #### 2\. Adding Two Lists
# This demonstrates how `map()` can apply a function to corresponding elements from multiple lists.


list1 = [1, 2, 3]
list2 = [10, 20, 30]

# Add corresponding elements from list1 and list2
added_lists = map(lambda x, y: x + y, list1, list2)

print(list(added_lists))
# Output: [11, 22, 33]


# ### Real-World Scenarios
# Here are code examples for some real-world applications of `map()`

##################################################################################################################################################

#### 3\. Data Cleaning

# Applying a cleaning function to a list of strings, such as removing whitespace.
# A list of strings with leading and trailing spaces

words_with_spaces = ["  hello  ", "  world ", " python "]

# Use the `str.strip` method to remove whitespace
cleaned_words = map(str.strip, words_with_spaces)

print(list(cleaned_words))
# Output: ['hello', 'world', 'python']

##################################################################################################################################################

# #### 4\. Type Conversion

# Converting a list of strings to integers.


string_numbers = ['1', '2', '3', '4']

# Convert each string to an integer
integer_numbers = map(int, string_numbers)

print(list(integer_numbers))
# Output: [1, 2, 3, 4]

##################################################################################################################################################

# #### 5\. Complex Transformations

# Transforming dictionary data within a list.


students = [
    {'name': 'Alice', 'score': 85},
    {'name': 'Bob', 'score': 92},
    {'name': 'Charlie', 'score': 78}
]

# Get a list of just the student names
student_names = map(lambda student: student['name'], students)

print(list(student_names))
# Output: ['Alice', 'Bob', 'Charlie']
